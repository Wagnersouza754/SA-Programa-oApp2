# Aplicativo de Transporte

**Estudante:** Wagner  
**Turma:** Rio Negrinho — Tarde  
**Unidade Curricular:** Programação de Aplicativos  
**Projeto:** Aplicativo de Transporte  

## 1. Sobre o projeto

O Aplicativo de Transporte foi desenvolvido com o objetivo de simular um sistema de transporte semelhante ao Uber.

O sistema permite cadastrar passageiros e motoristas, consultar informações, selecionar motoristas e simular corridas. Também utiliza um banco de dados SQLite para armazenar informações, permitindo que os registros permaneçam salvos mesmo depois que o programa é fechado.

## 2. Interface do aplicativo

A interface foi desenvolvida utilizando HTML, CSS e JavaScript.

Ela foi organizada para facilitar a utilização do aplicativo, permitindo que o usuário encontre as funcionalidades de maneira simples.

### Principais funcionalidades da interface

- Cadastro de passageiros.
- Cadastro de motoristas.
- Consulta dos motoristas cadastrados.
- Seleção de motoristas para as corridas.
- Escolha do tipo de transporte.
- Informações sobre origem e destino.
- Simulação de corridas.
- Exibição de valores e informações da viagem.
- Visualização de mapa, quando disponível.

## 3. Tecnologias utilizadas

- **HTML:** estrutura da interface, campos, botões e seções do aplicativo.
- **CSS:** aparência visual, cores, organização, espaçamentos e adaptação da interface.
- **JavaScript:** interações, validações no navegador e comunicação com o sistema.
- **Python:** processamento das informações e implementação das operações do sistema.
- **SQLite:** armazenamento permanente dos dados.

## 4. Funcionamento dos arquivos

### HTML

O HTML organiza os elementos que aparecem na tela, como formulários, botões, menus e áreas de consulta.

### CSS

O CSS define o visual do aplicativo, incluindo cores, fontes, tamanhos, posicionamento dos elementos e organização das telas.

### JavaScript

O JavaScript controla as interações da interface, recebe informações dos campos, executa ações dos botões e apresenta os resultados ao usuário.

### Python — app.py

O arquivo `app.py` concentra a lógica do sistema e a comunicação com o banco de dados.

Entre suas responsabilidades estão:

- Conectar ao banco SQLite.
- Inicializar a estrutura das tabelas.
- Cadastrar motoristas.
- Consultar motoristas.
- Editar informações.
- Excluir registros.
- Validar informações recebidas.
- Tratar erros durante as operações.

### Banco de dados — SQLite

O banco de dados armazena os registros dos motoristas e permite consultar e modificar essas informações.

A tabela de motoristas utiliza um identificador único (ID) como chave primária.

As operações CRUD são:

- **Create:** cadastrar novos motoristas.
- **Read:** consultar motoristas cadastrados.
- **Update:** editar informações existentes.
- **Delete:** excluir registros.

## 5. Organização dos arquivos

Estrutura prevista do projeto:

```text
APLICATIVO_DE_TRANSPORTE/
│
├── app.py
├── README.md
│
├── codigo/
│   └── app.py
│
├── banco_de_dados/
│   └── estrutura.sql
│
├── jogo.html
├── jogo.css
├── jogo.js
│
└── oapp2.db
```

Os nomes e caminhos devem corresponder aos arquivos efetivamente utilizados no projeto.

## 6. Inicialização do banco de dados

O banco de dados utiliza SQLite, que permite armazenar informações em um arquivo local.

Na inicialização, o Python estabelece a conexão com o banco e utiliza o arquivo `estrutura.sql` para criar a estrutura necessária das tabelas, caso ainda não exista.

O banco utilizado pelo projeto é `oapp2.db`.

## 7. Como executar o projeto

1. Abrir a pasta do projeto no Visual Studio Code.
2. Verificar se o Python está instalado.
3. Abrir o terminal integrado do VS Code.
4. Executar o arquivo Python responsável pela aplicação, conforme a estrutura do projeto.
5. Abrir a interface pelo endereço ou método configurado no aplicativo.

## 8. Validações e segurança dos dados

O sistema deve verificar as informações antes de armazená-las no banco de dados.

Algumas verificações importantes são:

- Impedir nomes vazios.
- Verificar se o modelo do veículo foi informado.
- Validar o formato da placa.
- Verificar se o ID informado existe.
- Evitar cadastros duplicados quando houver restrição de placa.
- Utilizar consultas parametrizadas para evitar problemas na execução dos comandos SQL.

As operações também devem tratar erros do SQLite e apresentar mensagens adequadas ao usuário.

## 9. Testes do sistema

Os principais testes realizados ou previstos são:

- Cadastrar dois motoristas fictícios.
- Consultar os motoristas cadastrados.
- Editar informações de um motorista.
- Excluir um motorista.
- Tentar editar um ID inexistente.
- Tentar cadastrar informações inválidas.
- Fechar e abrir novamente o programa para verificar a persistência dos dados.
- Verificar se os motoristas cadastrados aparecem na interface.

## 10. Considerações finais

O projeto tem como objetivo aplicar os conhecimentos de programação, desenvolvimento de interfaces, integração entre linguagens e utilização de banco de dados.

A implementação das operações CRUD permite gerenciar os motoristas de maneira organizada, enquanto a interface facilita a utilização das funcionalidades do aplicativo.

Com a integração entre Python, JavaScript, HTML, CSS e SQLite, o sistema demonstra na prática como diferentes tecnologias podem trabalhar juntas na construção de um aplicativo de transporte.