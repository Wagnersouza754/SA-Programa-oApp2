
-- BANCO DE DADOS DO APLICATIVO DE TRANSPORTE
-- Compatível com SQLite

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS motoristas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    placa TEXT NOT NULL UNIQUE,
    modalidade TEXT NOT NULL,
    idade INTEGER NOT NULL,
    avaliacao REAL NOT NULL DEFAULT 5.0,
    viagens INTEGER NOT NULL DEFAULT 0,
    disponivel INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS passageiros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    cpf TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS corridas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    passageiro_id INTEGER NOT NULL,
    motorista_id INTEGER NOT NULL,
    origem TEXT NOT NULL,
    destino TEXT NOT NULL,
    distancia REAL NOT NULL,
    pagamento TEXT NOT NULL,
    quantidade_passageiros INTEGER NOT NULL,
    valor REAL NOT NULL,

    FOREIGN KEY (passageiro_id)
        REFERENCES passageiros(id),

    FOREIGN KEY (motorista_id)
        REFERENCES motoristas(id)
);
