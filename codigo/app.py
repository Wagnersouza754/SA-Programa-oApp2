
from flask import Flask, jsonify, request, render_template, send_from_directory
import sqlite3
import re
import codigo_prova as regras

app = Flask(__name__)

# Usa o mesmo banco de dados do codigo_prova.py
regras.preparar_banco()


def conectar():
    return regras.conectar()


def resposta_erro(mensagem, status=400):
    return jsonify({"erro": mensagem}), status


def dados_json():
    return request.get_json(silent=True) or {}


def limpar_cpf(cpf):
    return re.sub(r"\D", "", str(cpf or ""))


def calcular_valor(modalidade, distancia):
    tarifas = {
        "MOTO": (3.00, 1.20),
        "TAXI": (6.00, 2.50),
        "ECONOMY": (5.00, 1.50),
        "COMFORT": (5.00, 2.20),
        "BLACK": (5.00, 3.50)
    }

    modalidade = modalidade.upper()

    if modalidade not in tarifas:
        raise ValueError("Modalidade inválida.")

    taxa_inicial, valor_km = tarifas[modalidade]
    return round(taxa_inicial + (float(distancia) * valor_km), 2)


# Abre a página principal
@app.route("/")
def inicio():
    return render_template("index.html")


# Mantém os caminhos usados no seu HTML
@app.route("/style.css")
def estilo():
    return send_from_directory("static", "style.css")


@app.route("/script.js")
def javascript():
    return send_from_directory("static", "script.js")


# Verifica se o servidor e o banco estão funcionando
@app.route("/api/status")
def status():
    return jsonify({
        "servidor": "online",
        "banco": "conectado"
    })


# ---------------- MOTORISTAS ----------------

@app.route("/api/motoristas", methods=["GET"])
def listar_motoristas():
    with conectar() as banco:
        motoristas = banco.execute("""
            SELECT id, nome, placa, modalidade, idade,
                   avaliacao, viagens, disponivel
            FROM motoristas
            ORDER BY id DESC
        """).fetchall()

    return jsonify([dict(m) for m in motoristas])


@app.route("/api/motoristas", methods=["POST"])
def cadastrar_motorista():
    dados = dados_json()

    nome = str(dados.get("nome", "")).strip()
    placa = str(dados.get("placa", "")).strip().upper()
    modalidade = str(
        dados.get("tipo", dados.get("modalidade", "ECONOMY"))
    ).strip().upper()

    if len(nome) < 3:
        return resposta_erro("Informe um nome válido.")

    if not re.fullmatch(r"[A-Z]{3}[0-9][A-Z0-9][0-9]{2}", placa):
        return resposta_erro("Informe uma placa válida.")

    if modalidade not in ("MOTO", "TAXI", "ECONOMY", "COMFORT", "BLACK"):
        return resposta_erro("Modalidade inválida.")

    try:
        idade = int(dados.get("idade", 30))
        if idade < 18 or idade > 100:
            return resposta_erro("A idade deve estar entre 18 e 100.")
    except (ValueError, TypeError):
        return resposta_erro("Idade inválida.")

    try:
        with conectar() as banco:
            cursor = banco.execute("""
                INSERT INTO motoristas
                (nome, placa, modalidade, idade, avaliacao, viagens, disponivel)
                VALUES (?, ?, ?, ?, 5.0, 0, 1)
            """, (nome, placa, modalidade, idade))

            motorista_id = cursor.lastrowid

        return jsonify({
            "mensagem": "Motorista cadastrado!",
            "id": motorista_id
        }), 201

    except sqlite3.IntegrityError:
        return resposta_erro("Essa placa já está cadastrada.", 409)


@app.route("/api/motoristas/<int:motorista_id>", methods=["PUT"])
def editar_motorista(motorista_id):
    dados = dados_json()

    campos = {
        "nome": dados.get("nome"),
        "placa": dados.get("placa"),
        "modalidade": dados.get("tipo", dados.get("modalidade"))
    }

    atualizacoes = []
    valores = []

    for campo, valor in campos.items():
        if valor is not None:
            valor = str(valor).strip()
            if campo == "placa":
                valor = valor.upper()
            if campo == "modalidade":
                valor = valor.upper()
            atualizacoes.append(f"{campo} = ?")
            valores.append(valor)

    if "idade" in dados:
        try:
            idade = int(dados["idade"])
            if idade < 18 or idade > 100:
                return resposta_erro("Idade inválida.")
            atualizacoes.append("idade = ?")
            valores.append(idade)
        except (ValueError, TypeError):
            return resposta_erro("Idade inválida.")

    if not atualizacoes:
        return resposta_erro("Nenhum dado foi enviado.")

    valores.append(motorista_id)

    try:
        with conectar() as banco:
            cursor = banco.execute(
                f"UPDATE motoristas SET {', '.join(atualizacoes)} WHERE id = ?",
                valores
            )

            if cursor.rowcount == 0:
                return resposta_erro("Motorista não encontrado.", 404)

        return jsonify({"mensagem": "Motorista atualizado!"})

    except sqlite3.IntegrityError:
        return resposta_erro("Essa placa já está cadastrada.", 409)


@app.route("/api/motoristas/<int:motorista_id>", methods=["DELETE"])
def excluir_motorista(motorista_id):
    try:
        with conectar() as banco:
            cursor = banco.execute(
                "DELETE FROM motoristas WHERE id = ?",
                (motorista_id,)
            )

            if cursor.rowcount == 0:
                return resposta_erro("Motorista não encontrado.", 404)

        return jsonify({"mensagem": "Motorista excluído!"})

    except sqlite3.IntegrityError:
        return resposta_erro(
            "Esse motorista possui corridas registradas e não pode ser excluído.",
            409
        )


# ---------------- PASSAGEIROS ----------------

@app.route("/api/passageiros", methods=["GET"])
def listar_passageiros():
    with conectar() as banco:
        passageiros = banco.execute("""
            SELECT id, nome, cpf
            FROM passageiros
            ORDER BY id DESC
        """).fetchall()

    return jsonify([dict(p) for p in passageiros])


@app.route("/api/passageiros", methods=["POST"])
def cadastrar_passageiro():
    dados = dados_json()

    nome = str(dados.get("nome", "")).strip()
    cpf = limpar_cpf(dados.get("cpf"))

    if len(nome) < 3:
        return resposta_erro("Informe um nome válido.")

    if len(cpf) != 11:
        return resposta_erro("O CPF deve conter 11 números.")

    try:
        with conectar() as banco:
            cursor = banco.execute("""
                INSERT INTO passageiros (nome, cpf)
                VALUES (?, ?)
            """, (nome, cpf))

            passageiro_id = cursor.lastrowid

        return jsonify({
            "mensagem": "Passageiro cadastrado!",
            "id": passageiro_id
        }), 201

    except sqlite3.IntegrityError:
        return resposta_erro("Esse CPF já está cadastrado.", 409)


@app.route("/api/passageiros/<int:passageiro_id>", methods=["PUT"])
def editar_passageiro(passageiro_id):
    dados = dados_json()

    nome = str(dados.get("nome", "")).strip()
    cpf = limpar_cpf(dados.get("cpf"))

    if len(nome) < 3 or len(cpf) != 11:
        return resposta_erro("Confira o nome e o CPF.")

    try:
        with conectar() as banco:
            cursor = banco.execute("""
                UPDATE passageiros
                SET nome = ?, cpf = ?
                WHERE id = ?
            """, (nome, cpf, passageiro_id))

            if cursor.rowcount == 0:
                return resposta_erro("Passageiro não encontrado.", 404)

        return jsonify({"mensagem": "Passageiro atualizado!"})

    except sqlite3.IntegrityError:
        return resposta_erro("Esse CPF já está cadastrado.", 409)


@app.route("/api/passageiros/<int:passageiro_id>", methods=["DELETE"])
def excluir_passageiro(passageiro_id):
    try:
        with conectar() as banco:
            cursor = banco.execute(
                "DELETE FROM passageiros WHERE id = ?",
                (passageiro_id,)
            )

            if cursor.rowcount == 0:
                return resposta_erro("Passageiro não encontrado.", 404)

        return jsonify({"mensagem": "Passageiro excluído!"})

    except sqlite3.IntegrityError:
        return resposta_erro(
            "Esse passageiro possui corridas registradas e não pode ser excluído.",
            409
        )


# ---------------- CORRIDAS ----------------

@app.route("/api/corridas", methods=["GET"])
def listar_corridas():
    with conectar() as banco:
        corridas = banco.execute("""
            SELECT
                c.id,
                p.nome AS passageiro,
                p.cpf,
                m.nome AS motorista,
                m.id AS motorista_id,
                m.modalidade,
                c.origem,
                c.destino,
                c.distancia,
                c.pagamento,
                c.quantidade_passageiros,
                c.valor
            FROM corridas c
            JOIN passageiros p ON p.id = c.passageiro_id
            JOIN motoristas m ON m.id = c.motorista_id
            ORDER BY c.id DESC
        """).fetchall()

    return jsonify([dict(c) for c in corridas])


@app.route("/api/corridas", methods=["POST"])
def cadastrar_corrida():
    dados = dados_json()

    cpf = limpar_cpf(dados.get("cpf"))
    origem = str(dados.get("origem", "")).strip()
    destino = str(dados.get("destino", "")).strip()
    modalidade = str(
        dados.get("tipo", dados.get("modalidade", "ECONOMY"))
    ).strip().upper()

    try:
        distancia = float(dados.get("distancia", 0))
        quantidade = int(dados.get("quantidade_passageiros", 1))
    except (ValueError, TypeError):
        return resposta_erro("Distância ou quantidade de passageiros inválida.")

    pagamento = str(dados.get("pagamento", "Dinheiro")).strip()

    if len(cpf) != 11:
        return resposta_erro("Informe um CPF válido.")

    if len(origem) < 2 or len(destino) < 2:
        return resposta_erro("Informe a origem e o destino.")

    if distancia <= 0 or distancia > 2000:
        return resposta_erro("Informe uma distância válida.")

    if quantidade < 1 or quantidade > 7:
        return resposta_erro("Quantidade de passageiros inválida.")

    try:
        valor = calcular_valor(modalidade, distancia)
    except ValueError as erro:
        return resposta_erro(str(erro))

    try:
        motorista_id = int(dados.get("motorista_id", 0))
    except (ValueError, TypeError):
        return resposta_erro("Motorista inválido.")

    with conectar() as banco:
        passageiro = banco.execute(
            "SELECT id FROM passageiros WHERE cpf = ?",
            (cpf,)
        ).fetchone()

        if not passageiro:
            return resposta_erro("Passageiro não encontrado. Cadastre primeiro.", 404)

        if motorista_id:
            motorista = banco.execute("""
                SELECT id, modalidade
                FROM motoristas
                WHERE id = ?
            """, (motorista_id,)).fetchone()
        else:
            motorista = banco.execute("""
                SELECT id, modalidade
                FROM motoristas
                WHERE modalidade = ? AND disponivel = 1
                ORDER BY avaliacao DESC
                LIMIT 1
            """, (modalidade,)).fetchone()

        if not motorista:
            return resposta_erro("Não há motorista disponível para essa modalidade.", 404)

        if motorista["modalidade"] != modalidade:
            return resposta_erro("O motorista escolhido não corresponde à modalidade.")

        cursor = banco.execute("""
            INSERT INTO corridas
            (passageiro_id, motorista_id, origem, destino, distancia,
             pagamento, quantidade_passageiros, valor)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            passageiro["id"],
            motorista["id"],
            origem,
            destino,
            distancia,
            pagamento,
            quantidade,
            valor
        ))

        banco.execute("""
            UPDATE motoristas
            SET viagens = viagens + 1
            WHERE id = ?
        """, (motorista["id"],))

        corrida_id = cursor.lastrowid

    return jsonify({
        "mensagem": "Corrida registrada com sucesso!",
        "id": corrida_id,
        "valor": valor
    }), 201


if __name__ == "__main__":
    print("Sistema Brasil de Ponta a Ponta iniciado!")
    print("Acesse: http://127.0.0.1:5000")
    app.run(debug=True)
