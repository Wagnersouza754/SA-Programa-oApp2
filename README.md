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
- Exibição de fotos e características dos motoristas.

## 3. Tecnologias utilizadas e suas versões

As tecnologias utilizadas no desenvolvimento do projeto são:

- **HTML5:** utilizado para estruturar a interface do aplicativo.
- **CSS3:** utilizado para personalizar o visual, as cores, os espaçamentos e a organização das telas.
- **JavaScript ES6:** utilizado para desenvolver as interações e funcionalidades da interface.
- **Python 3.12:** linguagem responsável pelo processamento das informações e pela lógica do sistema.
- **Flask 3.1:** framework Python utilizado para criar o servidor, disponibilizar as páginas e conectar o JavaScript ao Python por meio de rotas.
- **SQLite 3:** sistema de banco de dados utilizado para armazenar permanentemente os registros.
- **Visual Studio Code:** editor utilizado para desenvolver e organizar os arquivos do projeto.

*Observação: as versões indicadas são referências e devem ser conferidas com as versões efetivamente instaladas no computador.*

## 4. Funcionamento dos arquivos

### HTML

O HTML organiza os elementos que aparecem na tela, como formulários, botões, menus e áreas de consulta.

### CSS

O CSS define o visual do aplicativo, incluindo cores, fontes, tamanhos, posicionamento dos elementos e organização das telas.

### JavaScript

O JavaScript controla as interações da interface, recebe informações dos campos, executa ações dos botões e apresenta os resultados ao usuário. Também realiza a comunicação com o Flask.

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

### Flask

O Flask é um framework desenvolvido em Python que permite criar aplicações web.

Neste projeto, ele funciona como intermediário entre a interface desenvolvida em HTML, CSS e JavaScript e o código Python responsável pelo banco de dados.

Suas principais funções são:

- Inicializar o servidor local do aplicativo.
- Disponibilizar a interface para o navegador.
- Criar rotas para receber solicitações do JavaScript.
- Enviar informações entre a interface e o Python.
- Executar operações de cadastro, consulta, edição e exclusão.
- Retornar respostas para a interface apresentar ao usuário.

### Banco de dados — SQLite

O banco de dados armazena os registros dos motoristas e permite consultar e modificar essas informações.

A tabela de motoristas utiliza um identificador único (ID) como chave primária.

As operações CRUD são:

- **Create:** cadastrar novos motoristas.
- **Read:** consultar motoristas cadastrados.
- **Update:** editar informações existentes.
- **Delete:** excluir registros.

## 5. Integração entre as tecnologias

A integração funciona da seguinte maneira:

1. O usuário realiza uma ação na interface.
2. O JavaScript envia uma solicitação ao Flask.
3. O Flask recebe a solicitação e encaminha para a lógica Python.
4. O Python realiza a operação necessária no SQLite.
5. O Flask retorna o resultado.
6. O JavaScript atualiza as informações exibidas na tela.

Dessa forma, todas as tecnologias trabalham juntas para permitir o funcionamento do aplicativo.

## 6. Organização dos arquivos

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

## 7. Inicialização do banco de dados

O banco de dados utiliza SQLite, que permite armazenar informações em um arquivo local.

Na inicialização, o Python estabelece a conexão com o banco e utiliza o arquivo `estrutura.sql` para criar a estrutura necessária das tabelas, caso ainda não exista.

O banco utilizado pelo projeto é `oapp2.db`.

## 8. Como executar o projeto

1. Abrir a pasta do projeto no Visual Studio Code.
2. Verificar se o Python está instalado.
3. Abrir o terminal integrado do VS Code.
4. Instalar o Flask, caso ainda não esteja instalado:

```bash
python -m pip install Flask
```

5. Executar o arquivo principal:

```bash
python app.py
```

6. Acessar no navegador o endereço local apresentado pelo Flask no terminal, normalmente:

```text
http://127.0.0.1:5000
```

## 9. Validações e segurança dos dados

O sistema deve verificar as informações antes de armazená-las no banco de dados.

Algumas verificações importantes são:

- Impedir nomes vazios.
- Verificar se o modelo do veículo foi informado.
- Validar o formato da placa.
- Verificar se o ID informado existe.
- Evitar cadastros duplicados quando houver restrição de placa.
- Utilizar consultas parametrizadas para evitar problemas na execução dos comandos SQL.

As operações também devem tratar erros do SQLite e apresentar mensagens adequadas ao usuário.

## 10. Testes do sistema

Os principais testes realizados ou previstos são:

- Cadastrar dois motoristas fictícios.
- Consultar os motoristas cadastrados.
- Editar informações de um motorista.
- Excluir um motorista.
- Tentar editar um ID inexistente.
- Tentar cadastrar informações inválidas.
- Fechar e abrir novamente o programa para verificar a persistência dos dados.
- Verificar se os motoristas cadastrados aparecem na interface.
- Verificar se as operações realizadas pela interface são registradas no banco de dados.

## 11. Considerações finais

O projeto tem como objetivo aplicar os conhecimentos de programação, desenvolvimento de interfaces, integração entre linguagens e utilização de banco de dados.

A implementação das operações CRUD permite gerenciar os motoristas de maneira organizada, enquanto a interface facilita a utilização das funcionalidades do aplicativo.

Com a integração entre Python, Flask, JavaScript, HTML, CSS e SQLite, o sistema demonstra na prática como diferentes tecnologias podem trabalhar juntas na construção de um aplicativo de transporte.