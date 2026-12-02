
-- OPERACOES CRUD DO APLICATIVO
-- Compatível com SQLite

-- CADASTRAR MOTORISTA
INSERT INTO motoristas
(nome, placa, modalidade, idade, avaliacao, viagens)
VALUES
('Carlos Teste', 'ABC1D23', 'ECONOMY', 30, 4.8, 15);

-- CONSULTAR TODOS OS MOTORISTAS
SELECT * FROM motoristas;

-- CONSULTAR MOTORISTA POR ID
SELECT * FROM motoristas
WHERE id = 1;

-- EDITAR MOTORISTA
UPDATE motoristas
SET nome = 'Carlos Atualizado',
    avaliacao = 4.9
WHERE id = 1;

-- EXCLUIR MOTORISTA
-- Descomente apenas se quiser excluir o registro.
-- DELETE FROM motoristas WHERE id = 1;


-- CONSULTAR PASSAGEIROS
SELECT * FROM passageiros;

-- CONSULTAR HISTORICO DE CORRIDAS
SELECT * FROM corridas;
