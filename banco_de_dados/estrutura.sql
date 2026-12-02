PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS corridas;
DROP TABLE IF EXISTS passageiros;
DROP TABLE IF EXISTS motoristas;

CREATE TABLE motoristas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    placa TEXT NOT NULL,
    modalidade TEXT NOT NULL,
    idade INTEGER,
    avaliacao REAL DEFAULT 5.0,
    viagens INTEGER DEFAULT 0,
    disponivel INTEGER DEFAULT 1
);

CREATE TABLE passageiros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    cpf TEXT NOT NULL UNIQUE
);

CREATE TABLE corridas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    passageiro_id INTEGER NOT NULL,
    motorista_id INTEGER NOT NULL,
    origem TEXT NOT NULL,
    destino TEXT NOT NULL,
    distancia REAL NOT NULL,
    pagamento TEXT NOT NULL,
    quantidade_passageiros INTEGER NOT NULL,
    valor REAL NOT NULL,
    data_corrida TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (passageiro_id) REFERENCES passageiros(id),
    FOREIGN KEY (motorista_id) REFERENCES motoristas(id)
);