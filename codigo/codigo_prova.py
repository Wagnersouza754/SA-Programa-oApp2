import os 
import sqlite3
from pathlib import Path


# ==========================================================
# PROJETO: APLICATIVO DE TRANSPORTE
# Banco de dados com salvamento permanente
# ==========================================================

CAMINHO_BANCO = Path(__file__).with_name("transporte.db")


def conectar():
    db = sqlite3.connect(CAMINHO_BANCO)
    db.execute("PRAGMA foreign_keys = ON")
    return db


def preparar_banco():
    with conectar() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS motoristas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                placa TEXT NOT NULL UNIQUE,
                tipo_carro TEXT NOT NULL,
                idade INTEGER NOT NULL,
                marca TEXT NOT NULL,
                modelo TEXT NOT NULL,
                cor TEXT NOT NULL,
                ano INTEGER NOT NULL,
                avaliacao REAL NOT NULL,
                viagens INTEGER NOT NULL,
                telefone TEXT NOT NULL,
                disponivel INTEGER NOT NULL DEFAULT 1
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS passageiros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                cpf TEXT NOT NULL UNIQUE
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS corridas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                passageiro_cpf TEXT NOT NULL,
                motorista_placa TEXT NOT NULL,
                origem TEXT NOT NULL,
                destino TEXT NOT NULL,
                distancia REAL NOT NULL,
                pagamento TEXT NOT NULL,
                quantidade_passageiros INTEGER NOT NULL,
                valor REAL NOT NULL
            )
        """)


# ==========================================================
# CLASSES
# ==========================================================

class Motorista:

    def __init__(self, nome, placa, tipo_carro, idade, marca,
                 modelo, cor, ano, avaliacao, viagens, telefone):

        self.nome = nome
        self.placa = placa
        self.tipo_carro = tipo_carro
        self.idade = idade
        self.marca = marca
        self.modelo = modelo
        self.cor = cor
        self.ano = ano
        self.avaliacao = avaliacao
        self.viagens = viagens
        self.telefone = telefone
        self.disponivel = True


class Passageiro:

    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf


class Corrida:

    def __init__(self, passageiro, motorista, origem, destino,
                 distancia, pagamento, quantidade_passageiros):

        self.passageiro = passageiro
        self.motorista = motorista
        self.origem = origem
        self.destino = destino
        self.distancia = distancia
        self.pagamento = pagamento
        self.quantidade_passageiros = quantidade_passageiros
        self.valor = 0

        self.calcular_preco()

    def calcular_preco(self):

        tarifas = {
            "MOTO": (3.00, 1.20),
            "TAXI": (6.00, 2.50),
            "ECONOMY": (5.00, 1.50),
            "COMFORT": (5.00, 2.20),
            "BLACK": (5.00, 3.50)
        }

        bandeirada, preco_km = tarifas[self.motorista.tipo_carro]
        self.valor = round(bandeirada + self.distancia * preco_km, 2)


# ==========================================================
# LISTAS E CARREGAMENTO DO BANCO
# ==========================================================

lista_motoristas = []
lista_passageiros = []
lista_corridas = []


def carregar_dados():

    lista_motoristas.clear()
    lista_passageiros.clear()
    lista_corridas.clear()

    with conectar() as db:

        motoristas = db.execute(
            "SELECT * FROM motoristas ORDER BY id"
        ).fetchall()

        passageiros = db.execute(
            "SELECT * FROM passageiros ORDER BY id"
        ).fetchall()

        corridas = db.execute(
            "SELECT * FROM corridas ORDER BY id"
        ).fetchall()

    for m in motoristas:

        motorista = Motorista(
            m[1], m[2], m[3], m[4], m[5],
            m[6], m[7], m[8], m[9], m[10], m[11]
        )

        motorista.disponivel = bool(m[12])
        lista_motoristas.append(motorista)

    for p in passageiros:
        lista_passageiros.append(Passageiro(p[1], p[2]))

    passageiros_por_cpf = {
        p.cpf: p for p in lista_passageiros
    }

    motoristas_por_placa = {
        m.placa: m for m in lista_motoristas
    }

    for c in corridas:

        passageiro = passageiros_por_cpf.get(c[1])
        motorista = motoristas_por_placa.get(c[2])

        if passageiro and motorista:

            corrida = Corrida(
                passageiro,
                motorista,
                c[3],
                c[4],
                c[5],
                c[6],
                c[7]
            )

            corrida.valor = c[8]
            lista_corridas.append(corrida)


# ==========================================================
# CADASTRO DE MOTORISTA
# ==========================================================

def cadastrar_motorista():

    print("\n===== CADASTRO DE MOTORISTA =====")

    nome = input("Digite o nome do motorista: ").strip()

    if len(nome) < 3:
        print("Nome inválido!")
        return

    try:
        idade = int(input("Digite a idade do motorista: "))

        if idade < 18 or idade > 100:
            print("Idade inválida!")
            return

    except ValueError:
        print("Digite uma idade válida.")
        return

    telefone = input("Digite o telefone para contato: ").strip()
    placa = input("Digite a placa do veículo: ").strip().upper()

    if len(placa) != 7:
        print("Placa inválida!")
        return

    if any(m.placa == placa for m in lista_motoristas):
        print("Essa placa já está cadastrada!")
        return

    print("\n===== DADOS DO VEÍCULO =====")

    marca = input("Qual é a marca do veículo? ").strip()
    modelo = input("Qual é o modelo do veículo? ").strip()
    cor = input("Qual é a cor do veículo? ").strip()

    try:
        ano = int(input("Qual é o ano do veículo? "))

        if ano < 1900 or ano > 2026:
            print("Ano inválido!")
            return

    except ValueError:
        print("Digite um ano válido.")
        return

    print("\n===== MODALIDADE DE TRANSPORTE =====")
    print("1 - Uber Moto")
    print("2 - Uber Taxi")
    print("3 - Economy / UberX")
    print("4 - Comfort")
    print("5 - Black")

    categorias = {
        "1": "MOTO",
        "2": "TAXI",
        "3": "ECONOMY",
        "4": "COMFORT",
        "5": "BLACK"
    }

    tipo = input("Escolha uma modalidade: ").strip()

    if tipo not in categorias:
        print("Modalidade inválida!")
        return

    tipo = categorias[tipo]

    try:
        avaliacao = float(input("Nota do motorista (0 a 5): "))

        if avaliacao < 0 or avaliacao > 5:
            print("Avaliação inválida!")
            return

        viagens = int(input("Quantas viagens já realizou? "))

        if viagens < 0:
            print("Quantidade inválida!")
            return

    except ValueError:
        print("Digite valores válidos.")
        return

    novo_motorista = Motorista(
        nome, placa, tipo, idade, marca, modelo,
        cor, ano, avaliacao, viagens, telefone
    )

    try:
        with conectar() as db:
            db.execute("""
                INSERT INTO motoristas
                (nome, placa, tipo_carro, idade, marca, modelo,
                 cor, ano, avaliacao, viagens, telefone, disponivel)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
            """, (
                nome, placa, tipo, idade, marca, modelo,
                cor, ano, avaliacao, viagens, telefone
            ))

        lista_motoristas.append(novo_motorista)

        print("\nMotorista cadastrado e salvo com sucesso!")

    except sqlite3.IntegrityError:
        print("Essa placa já está cadastrada no banco de dados!")


# ==========================================================
# CADASTRO DE PASSAGEIRO
# ==========================================================

def cadastrar_passageiro():

    print("\n===== CADASTRO DE PASSAGEIRO =====")

    nome = input("Digite o nome do passageiro: ").strip()

    if len(nome) < 3:
        print("Nome inválido!")
        return

    cpf = input("Digite o CPF (somente números): ").strip()

    if len(cpf) != 11 or not cpf.isdigit():
        print("CPF inválido!")
        return

    if any(p.cpf == cpf for p in lista_passageiros):
        print("Esse CPF já possui cadastro!")
        return

    novo_passageiro = Passageiro(nome, cpf)

    try:
        with conectar() as db:
            db.execute("""
                INSERT INTO passageiros (nome, cpf)
                VALUES (?, ?)
            """, (nome, cpf))

        lista_passageiros.append(novo_passageiro)

        print("\nPassageiro cadastrado e salvo com sucesso!")

    except sqlite3.IntegrityError:
        print("Esse CPF já está cadastrado no banco!")


# ==========================================================
# INFORMAÇÕES DO MOTORISTA
# ==========================================================

def mostrar_motorista(motorista):

    nomes_modalidades = {
        "MOTO": "Uber Moto",
        "TAXI": "Uber Taxi",
        "ECONOMY": "Economy / UberX",
        "COMFORT": "Uber Comfort",
        "BLACK": "Uber Black"
    }

    print("\n================================")
    print("       DADOS DO MOTORISTA")
    print("================================")

    print("Nome:", motorista.nome)
    print("Idade:", motorista.idade, "anos")
    print("Telefone:", motorista.telefone)
    print("Avaliação:", motorista.avaliacao, "de 5 estrelas")
    print("Viagens realizadas:", motorista.viagens)

    print("\n===== INFORMAÇÕES DO VEÍCULO =====")

    print("Marca:", motorista.marca)
    print("Modelo:", motorista.modelo)
    print("Cor:", motorista.cor)
    print("Ano:", motorista.ano)
    print("Placa:", motorista.placa)
    print("Modalidade:", nomes_modalidades[motorista.tipo_carro])

    print("\nPrevisão ilustrativa de chegada: 5 minutos")


# ==========================================================
# SOLICITAÇÃO DE CORRIDA
# ==========================================================

def pedir_corrida():

    print("\n===== SOLICITAR UMA CORRIDA =====")

    if not lista_passageiros:
        print("Cadastre um passageiro primeiro.")
        return

    if not lista_motoristas:
        print("Não existem motoristas cadastrados.")
        return

    cpf = input("Digite o CPF do passageiro: ").strip()

    passageiro = next(
        (p for p in lista_passageiros if p.cpf == cpf), None
    )

    if passageiro is None:
        print("Passageiro não encontrado!")
        return

    print("\nOlá,", passageiro.nome + "!")

    origem = input("Local de saída: ").strip()
    destino = input("Destino: ").strip()

    if not origem or not destino:
        print("Informe a origem e o destino.")
        return

    try:
        distancia = float(input("Distância da viagem em KM: "))

        if distancia <= 0:
            print("A distância deve ser maior que zero.")
            return

    except ValueError:
        print("Distância inválida!")
        return

    print("\n===== MODALIDADES =====")
    print("1 - Uber Moto")
    print("2 - Uber Taxi")
    print("3 - Economy / UberX")
    print("4 - Comfort")
    print("5 - Black")

    categorias = {
        "1": "MOTO",
        "2": "TAXI",
        "3": "ECONOMY",
        "4": "COMFORT",
        "5": "BLACK"
    }

    escolha_tipo = input("Escolha uma modalidade: ").strip()

    if escolha_tipo not in categorias:
        print("Modalidade inválida!")
        return

    tipo = categorias[escolha_tipo]

    try:
        quantidade = int(input("Quantas pessoas vão viajar? "))

        if quantidade < 1:
            print("Informe pelo menos uma pessoa.")
            return

        if tipo == "MOTO" and quantidade > 1:
            print("Uber Moto permite apenas um passageiro.")
            return

        if tipo != "MOTO" and quantidade > 4:
            print("Essa modalidade permite até quatro passageiros.")
            return

    except ValueError:
        print("Quantidade inválida!")
        return

    motoristas_disponiveis = [
        m for m in lista_motoristas
        if m.tipo_carro == tipo and m.disponivel
    ]

    if not motoristas_disponiveis:
        print("Não existem motoristas disponíveis nessa modalidade.")
        return

    print("\n===== MOTORISTAS DISPONÍVEIS =====")

    for i, motorista in enumerate(motoristas_disponiveis, 1):
        print("\nOpção:", i)
        print("Motorista:", motorista.nome)
        print("Veículo:", motorista.marca, motorista.modelo)
        print("Cor:", motorista.cor)
        print("Placa:", motorista.placa)
        print("Avaliação:", motorista.avaliacao)

    try:
        escolha = int(input("\nEscolha o motorista: "))

        if escolha < 1 or escolha > len(motoristas_disponiveis):
            print("Opção inválida!")
            return

    except ValueError:
        print("Digite um número válido.")
        return

    motorista = motoristas_disponiveis[escolha - 1]

    mostrar_motorista(motorista)

    corrida_provisoria = Corrida(
        passageiro, motorista, origem, destino,
        distancia, "", quantidade
    )

    print("\n===== RESUMO DA VIAGEM =====")
    print("Passageiro:", passageiro.nome)
    print("Origem:", origem)
    print("Destino:", destino)
    print("Distância:", distancia, "KM")
    print("Modalidade:", tipo)
    print("Passageiros:", quantidade)
    print("Valor estimado: R$", corrida_provisoria.valor)

    print("\n===== FORMA DE PAGAMENTO =====")
    print("1 - Dinheiro")
    print("2 - PIX")
    print("3 - Cartão de crédito")
    print("4 - Cartão de débito")

    formas = {
        "1": "Dinheiro",
        "2": "PIX",
        "3": "Cartão de crédito",
        "4": "Cartão de débito"
    }

    pagamento = input("Escolha o pagamento: ").strip()

    if pagamento not in formas:
        print("Pagamento inválido!")
        return

    pagamento = formas[pagamento]

    print("\n===== CONFIRMAÇÃO =====")
    print("Motorista:", motorista.nome)
    print("Veículo:", motorista.marca, motorista.modelo)
    print("Placa:", motorista.placa)
    print("Pagamento:", pagamento)
    print("Valor total: R$", corrida_provisoria.valor)

    confirmar = input("Confirmar corrida? (S/N): ").strip().upper()

    if confirmar != "S":
        print("Corrida cancelada.")
        return

    nova_corrida = Corrida(
        passageiro, motorista, origem, destino,
        distancia, pagamento, quantidade
    )

    # A corrida e a disponibilidade são salvas juntas no banco.
    try:
        with conectar() as db:
            db.execute("""
                INSERT INTO corridas
                (passageiro_cpf, motorista_placa, origem, destino,
                 distancia, pagamento, quantidade_passageiros, valor)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                passageiro.cpf,
                motorista.placa,
                origem,
                destino,
                distancia,
                pagamento,
                quantidade,
                nova_corrida.valor
            ))

            db.execute("""
                UPDATE motoristas
                SET disponivel = 0, viagens = viagens + 1
                WHERE placa = ?
            """, (motorista.placa,))

        motorista.disponivel = False
        motorista.viagens += 1
        lista_corridas.append(nova_corrida)

        print("\n================================")
        print("       CORRIDA CONFIRMADA!")
        print("================================")
        print("Passageiro:", passageiro.nome)
        print("Motorista:", motorista.nome)
        print("Veículo:", motorista.marca, motorista.modelo)
        print("Placa:", motorista.placa)
        print("Origem:", origem)
        print("Destino:", destino)
        print("Distância:", distancia, "KM")
        print("Pagamento:", pagamento)
        print("Valor total: R$", nova_corrida.valor)
        print("\nCorrida salva no banco de dados!")

    except sqlite3.Error as e:
        print("Erro ao salvar a corrida:", e)


# ==========================================================
# HISTÓRICO DE CORRIDAS
# ==========================================================

def ver_corridas():

    print("\n===== HISTÓRICO DE CORRIDAS =====")

    if not lista_corridas:
        print("Ainda não existem corridas cadastradas.")
        return

    for numero, corrida in enumerate(lista_corridas, 1):

        print("\n================================")
        print("CORRIDA NÚMERO:", numero)
        print("================================")

        print("Passageiro:", corrida.passageiro.nome)
        print("Motorista:", corrida.motorista.nome)

        print("Veículo:", corrida.motorista.marca,
              corrida.motorista.modelo)

        print("Placa:", corrida.motorista.placa)
        print("Idade do motorista:", corrida.motorista.idade)
        print("Avaliação:", corrida.motorista.avaliacao)
        print("Modalidade:", corrida.motorista.tipo_carro)
        print("Origem:", corrida.origem)
        print("Destino:", corrida.destino)
        print("Distância:", corrida.distancia, "KM")
        print("Passageiros:", corrida.quantidade_passageiros)
        print("Pagamento:", corrida.pagamento)
        print("Valor: R$", corrida.valor)


# ==========================================================
# MENU PRINCIPAL
# ==========================================================

def menu():

    preparar_banco()
    carregar_dados()

    print("\nDados anteriores carregados com sucesso!")
    print("Motoristas:", len(lista_motoristas))
    print("Passageiros:", len(lista_passageiros))
    print("Corridas:", len(lista_corridas))

    while True:

        print("\n================================")
        print("       APP DE TRANSPORTE")
        print("================================")

        print("1 - Cadastrar motorista")
        print("2 - Cadastrar passageiro")
        print("3 - Solicitar corrida")
        print("4 - Ver histórico de corridas")
        print("0 - Sair")

        opcao = input("\nO que deseja fazer? ").strip()

        if opcao == "1":
            cadastrar_motorista()

        elif opcao == "2":
            cadastrar_passageiro()

        elif opcao == "3":
            pedir_corrida()

        elif opcao == "4":
            ver_corridas()

        elif opcao == "0":
            print("\nObrigado por utilizar nosso aplicativo!")
            print("Seus dados continuam salvos no banco.")
            break

        else:
            print("Opção inválida! Escolha uma opção do menu.")


if __name__ == "__main__":
    menu()
