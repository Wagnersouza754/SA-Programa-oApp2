import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'banco_de_dados', 'oapp2.db')

def conectar():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = conectar()
    with open(os.path.join(os.path.dirname(__file__), '..', 'banco_de_dados', 'estrutura.sql'), 'r', encoding='utf-8') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

def cadastrar_motorista(nome, carro, placa):
    conn = conectar()
    conn.execute("INSERT INTO motoristas (nome, carro, placa) VALUES (?,?,?)", (nome, carro, placa))
    conn.commit()
    conn.close()

def consultar_motoristas():
    conn = conectar()
    rows = conn.execute("SELECT * FROM motoristas").fetchall()
    conn.close()
    return rows

def editar_motorista(id, nome, carro, placa):
    conn = conectar()
    conn.execute("UPDATE motoristas SET nome=?, carro=?, placa=? WHERE id=?", (nome, carro, placa, id))
    conn.commit()
    conn.close()

def excluir_motorista(id):
    conn = conectar()
    conn.execute("DELETE FROM motoristas WHERE id=?", (id,))
    conn.commit()
    conn.close()

# MENU - DEMONSTRAÇÃO
if __name__ == "__main__":
    init_db()
    while True:
        print("\n--- PROVA B4 - CRUD MOTORISTA ---")
        print("1 - Cadastrar")
        print("2 - Consultar (Read)")
        print("3 - Editar (Update)")
        print("4 - Excluir (Delete)")
        print("0 - Sair")
        op = input("Opção: ")

        if op == "1":
            n = input("Nome: "); c = input("Carro: "); p = input("Placa: ")
            cadastrar_motorista(n,c,p)
            print("Cadastrado e salvo no banco!")
        elif op == "2":
            for m in consultar_motoristas():
                print(f"{m['id']} - {m['nome']} | {m['carro']} | {m['placa']}")
        elif op == "3":
            id = input("ID para editar: ")
            n = input("Novo nome: "); c = input("Novo carro: "); p = input("Nova placa: ")
            editar_motorista(id,n,c,p)
            print("Editado!")
        elif op == "4":
            id = input("ID para excluir: ")
            excluir_motorista(id)
            print("Excluído!")
        elif op == "0":
            break
