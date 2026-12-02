-- ========== CREATE (Cadastrar) ==========
INSERT INTO motoristas (nome, placa, modalidade, idade) VALUES ('João Silva', 'ABC1234', 'Carro', 30);
INSERT INTO passageiros (nome, cpf) VALUES ('Maria Souza', '12345678900');
INSERT INTO corridas (passageiro_id, motorista_id, origem, destino, distancia, pagamento, quantidade_passageiros, valor) VALUES (1, 1, 'Centro', 'Bairro', 5.5, 'Pix', 1, 25.00);

-- ========== READ (Ler / Listar) ==========
SELECT * FROM motoristas;
SELECT * FROM passageiros;
SELECT * FROM corridas;
-- Histórico completo com JOIN (o que aparece na interface)
SELECT c.id, p.nome as passageiro, m.nome as motorista, c.origem, c.destino, c.valor, c.pagamento FROM corridas c JOIN passageiros p ON c.passageiro_id = p.id JOIN motoristas m ON c.motorista_id = m.id;

-- ========== UPDATE (Atualizar) ==========
UPDATE motoristas SET disponivel = 0, viagens = viagens + 1 WHERE id = 1;
UPDATE passageiros SET nome = 'Maria Atualizada' WHERE id = 1;
UPDATE corridas SET valor = 30.00 WHERE id = 1;

-- ========== DELETE (Deletar) ==========
-- DELETE FROM corridas WHERE id = 1;
-- DELETE FROM motoristas WHERE id = 1;
-- DELETE FROM passageiros WHERE id = 1;