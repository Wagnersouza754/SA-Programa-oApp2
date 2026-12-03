# Devolutiva formativa — B4 da SA

**Estudante:** Wagner  
**Turma:** Rio Negrinho — Tarde  
**Unidade Curricular:** Programação de Aplicativos  
**Projeto:** Aplicativo de transporte  
**Atividade:** Banco de dados e operações CRUD  
**Referência da revisão:** 02/12/2026  
**Arquivos analisados:** `codigo/app.py` e referência ao arquivo `banco_de_dados/estrutura.sql`

## O que você já conseguiu desenvolver

Wagner, nesta etapa você concentrou o desenvolvimento em uma funcionalidade específica do aplicativo de transporte: o gerenciamento dos motoristas.

O código apresenta um menu de demonstração que permite cadastrar, consultar, editar e excluir registros diretamente no SQLite.

Essa abordagem é adequada para demonstrar os conceitos trabalhados na atividade, mesmo sem depender inicialmente das funcionalidades de mapa e simulação de corridas.

Pontos positivos identificados:

- Utilização do SQLite para armazenamento dos registros.
- Organização do caminho do banco `oapp2.db`.
- Criação de uma função específica para conexão.
- Utilização do arquivo `estrutura.sql` durante a inicialização.
- Desenvolvimento de funções independentes para cada operação CRUD.
- Utilização de consultas parametrizadas.
- Confirmação das alterações por meio de commit.
- Implementação de um menu que permite realizar diferentes operações durante a execução.

## Comparação com a devolutiva anterior

### 1. Persistência das informações — ATENDIDO NO CÓDIGO

Os registros dos motoristas passaram a ser armazenados no SQLite.

### 2. Implementação das quatro operações CRUD — ATENDIDO

Foram identificadas as seguintes funções:

- `cadastrar_motorista()`
- `consultar_motoristas()`
- `editar_motorista()`
- `excluir_motorista()`

Cada função possui uma responsabilidade específica.

### 3. Integração com a interface de transporte — A DEMONSTRAR

A versão atual utiliza um menu de terminal.

Ainda é necessário demonstrar como a interface desenvolvida anteriormente poderá utilizar essas mesmas operações.

### 4. Validação das informações — PARCIALMENTE ATENDIDO

O programa recebe nome, veículo, placa e identificador, porém precisa ampliar as verificações antes de enviar essas informações ao banco.

## O que precisa ser corrigido

### 5. Evitar mensagens de sucesso em operações inválidas

O menu apresenta mensagens como:

    Editado!

    Excluído!

Entretanto, essas mensagens são exibidas após a chamada das funções, sem verificar se algum registro foi realmente alterado.

Exemplo:

- O banco possui motoristas com IDs 1 e 2.
- O usuário solicita a exclusão do ID 50.
- Nenhum registro é encontrado.
- O programa pode apresentar uma mensagem indicando que a exclusão foi realizada.

**Como melhorar:** utilizar a propriedade `rowcount` do cursor para identificar a quantidade de registros afetados.

Exemplo:

    cursor = conn.execute(
        "DELETE FROM motoristas WHERE id = ?",
        (id,)
    )

    if cursor.rowcount == 0:
        print("Motorista não encontrado.")
    else:
        print("Motorista excluído.")

A confirmação da operação também deve considerar o sucesso do commit.

### 6. Validar as informações cadastradas

As funções recebem diretamente os valores informados pelo usuário.

Implemente verificações para impedir:

- Nome vazio.
- Modelo de veículo não informado.
- Placa inválida.
- Identificador incorreto.
- Cadastro duplicado de placa, caso essa seja uma restrição do sistema.

### 7. Melhorar o tratamento de exceções

Uma operação pode falhar por problemas de conexão, estrutura do banco ou restrições de integridade.

Utilize `try`, `except` e `finally`, ou gerenciadores de contexto, para tratar esses problemas.

O programa precisa apresentar uma mensagem compreensível em vez de simplesmente encerrar a execução.

## Oportunidades de melhoria

### 8. Integrar o CRUD à interface existente

A interface anterior apresentava funcionalidades de transporte, cadastro de passageiros, mapas e solicitação de corridas.

Não é necessário refazer toda essa interface.

Reaproveite as funções desenvolvidas nesta atividade para que os motoristas cadastrados no banco possam aparecer também na aplicação.

Uma possível evolução é:

1. Registrar o motorista no SQLite.
2. Consultar os motoristas disponíveis.
3. Selecionar um motorista para uma corrida simulada.
4. Registrar posteriormente a corrida em outra tabela.

## Testes recomendados

| Teste | Resultado esperado |
|---|---|
| Cadastrar dois motoristas fictícios | Ambos são registrados com IDs diferentes |
| Alterar a placa do primeiro motorista | Somente o registro selecionado é atualizado |
| Excluir o segundo motorista | O primeiro permanece disponível |
| Editar um ID inexistente | O sistema informa que o registro não foi encontrado |
| Informar uma placa inválida | A operação é rejeitada após implementar a validação |
| Encerrar e executar novamente | Os registros continuam disponíveis |
| Consultar motoristas pela interface | São exibidos os dados armazenados no banco |

## Prioridades para a próxima versão

- [ ] Corrigir as mensagens de sucesso indevido.
- [ ] Implementar validações dos campos.
- [ ] Tratar exceções do SQLite.
- [ ] Integrar o CRUD à interface de transporte.
- [ ] Documentar a inicialização do banco.

## Mensagem final

Wagner, o menu desenvolvido atende ao objetivo de demonstrar as quatro operações fundamentais do CRUD.

Seu próximo desafio é aproveitar essas funções dentro do aplicativo de transporte que você já havia desenvolvido.

Não é necessário aumentar excessivamente a quantidade de funcionalidades. Priorize a integração entre o cadastro de motoristas e a interface.

Procure demonstrar que os registros apresentados ao usuário correspondem aos dados efetivamente armazenados no SQLite.
