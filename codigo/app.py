from flask import Flask, request, jsonify, send_file
import sqlite3
import os

BASE = os.path.dirname(os.path.abspath(__file__))
BANCO = os.path.join(BASE, "banco.db")
app = Flask(__name__)

def conectar():
    conn = sqlite3.connect(BANCO)
    conn.row_factory = sqlite3.Row
    return conn

def criar_banco():
    conn = conectar()
    conn.execute("CREATE TABLE IF NOT EXISTS motoristas (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, carro TEXT, placa TEXT, foto TEXT)")
    conn.execute("CREATE TABLE IF NOT EXISTS passageiros (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, telefone TEXT)")
    conn.execute("CREATE TABLE IF NOT EXISTS corridas (id INTEGER PRIMARY KEY AUTOINCREMENT, origem TEXT, destino TEXT, km REAL, valor REAL, passageiro TEXT, motorista TEXT, pagamento TEXT)")
    conn.commit(); conn.close()

criar_banco()

@app.route("/")
def inicio():
    return send_file(os.path.join(BASE, "index.html"))

@app.route("/style.css")
def css():
    return send_file(os.path.join(BASE, "style.css"), mimetype="text/css")

@app.route("/script.js")
def js():
    return send_file(os.path.join(BASE, "script.js"), mimetype="application/javascript")

@app.route("/api/motoristas", methods=["GET", "POST"])
def motoristas():
    conn = conectar()
    if request.method == "POST":
        d = request.get_json(force=True)
        conn.execute("INSERT INTO motoristas (nome, carro, placa, foto) VALUES (?,?,?,?)", (d.get("nome"), d.get("carro"), d.get("placa"), d.get("foto","")))
        conn.commit(); conn.close()
        return jsonify({"ok": True})
    dados = [dict(r) for r in conn.execute("SELECT * FROM motoristas").fetchall()]
    conn.close()
    return jsonify(dados)

@app.route("/api/passageiros", methods=["GET", "POST"])
def passageiros():
    conn = conectar()
    if request.method == "POST":
        d = request.get_json(force=True)
        print("PASSAGEIRO RECEBIDO:", d)
        if not d.get("nome") or not d.get("telefone"):
            conn.close()
            return jsonify({"ok": False, "erro": "faltando nome/telefone"}), 400
        conn.execute("INSERT INTO passageiros (nome, telefone) VALUES (?,?)", (d.get("nome"), d.get("telefone")))
        conn.commit(); conn.close()
        return jsonify({"ok": True})
    dados = [dict(r) for r in conn.execute("SELECT * FROM passageiros").fetchall()]
    conn.close()
    return jsonify(dados)

@app.route("/api/corridas", methods=["GET", "POST"])
def corridas():
    conn = conectar()
    if request.method == "POST":
        d = request.get_json(force=True)
        conn.execute("INSERT INTO corridas (origem, destino, km, valor, passageiro, motorista, pagamento) VALUES (?,?,?,?,?,?,?)", (d.get("origem"), d.get("destino"), d.get("km"), d.get("valor"), d.get("passageiro"), d.get("motorista"), d.get("pagamento")))
        conn.commit(); conn.close()
        return jsonify({"ok": True})
    dados = [dict(r) for r in conn.execute("SELECT * FROM corridas").fetchall()]
    conn.close()
    return jsonify(dados)

if __name__ == "__main__":
    print("Abrindo em http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=True)