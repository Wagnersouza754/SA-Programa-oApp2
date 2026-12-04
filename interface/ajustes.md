# RELATÓRIO DE ERROS - BRASIL DE PONTA A PONTA

## 1. ERRO: CÓDIGO DUPLICADO

O maior erro que eu tive foi o arquivo `index.html` estar duplicado.

Quando fui colar, acabaram ficando dois códigos completos dentro do mesmo arquivo. Ou seja, tinha duas vezes a estrutura toda, duas vezes as abas de Motoristas, Passageiros, Corrida, Mapa e Histórico.

Isso fez o navegador se confundir. Alguns botões não funcionavam, algumas abas não trocavam e o botão de Limpar Tudo sumia.

Também ficaram campos com os mesmos nomes, como nome do motorista, placa e carro. O sistema podia identificar o campo errado.

**Como corrigi:** apaguei a segunda cópia inteira e deixei apenas um código completo, mantendo a versão mais completa e organizando os campos e títulos.

## 2. ERRO: O ENTER NÃO FUNCIONAVA NA VALIDAÇÃO DOS CAMPOS

O segundo erro foi o ENTER não funcionar.

Quando eu digitava o nome, a placa e o carro e apertava ENTER, não acontecia nada. Só funcionava quando clicava com o mouse no botão Cadastrar.

Isso aconteceu porque o sistema estava preparado apenas para o clique do mouse, e não para o teclado.

**Como corrigi:** configurei o formulário para reconhecer também a tecla ENTER. Agora, tanto o clique quanto o ENTER chamam a mesma função de cadastro e executam as validações.

## 3. ERRO: OS DADOS NÃO FICAVAM SALVOS

Outro erro que encontrei foi que alguns dados cadastrados desapareciam quando eu fechava ou atualizava a página.

Eu cadastrava um motorista ou passageiro, aparecia tudo certo na tela, mas depois os dados não estavam mais lá.

Isso acontecia porque as informações não estavam sendo gravadas corretamente no banco de dados.

**Como corrigi:** comecei a integrar o sistema com o banco de dados SQLite, para permitir que os cadastros fossem salvos e consultados novamente quando o aplicativo fosse iniciado.

## 4. ERRO: FALTA DE VALIDAÇÃO NOS CADASTROS

Outro problema foi que o sistema permitia tentar cadastrar informações incompletas ou incorretas.

Por exemplo, era possível deixar campos vazios, digitar uma placa fora do formato correto ou tentar cadastrar informações repetidas.

Isso poderia deixar os cadastros desorganizados e causar problemas na hora de solicitar uma corrida.

**Como corrigi:** melhorei as validações dos campos. Agora, o sistema verifica se as informações obrigatórias foram preenchidas e se estão no formato correto antes de permitir o cadastro.

## 5. ERRO: PROBLEMAS NA COMUNICAÇÃO ENTRE HTML, CSS, JAVASCRIPT E PYTHON

Outro erro foi a dificuldade de comunicação entre os arquivos do projeto.

Em alguns momentos, o HTML não conseguia chamar corretamente as funções do JavaScript, e o Python não recebia as informações enviadas pela interface.

Isso fazia alguns botões não responderem e algumas informações não aparecerem corretamente na tela.

**Como corrigi:** organizei a comunicação entre os arquivos, ajustando as funções do JavaScript e as rotas do Python com Flask. Assim, a interface consegue enviar as informações para o servidor, e o servidor pode processar os dados e retornar os resultados.

## 6. O QUE EU APRENDI

Aprendi que não pode ter código duplicado no mesmo arquivo, porque isso pode causar conflitos.

Aprendi que o ENTER precisa estar configurado para funcionar junto com os botões.

Também aprendi que os dados precisam ser salvos corretamente no banco de dados para não desaparecerem.

Aprendi a importância de validar os campos antes de permitir um cadastro.

Por último, aprendi que os arquivos HTML, CSS, JavaScript e Python precisam estar corretamente conectados para que todas as funções do aplicativo funcionem.

Com esses cinco erros identificados e trabalhados, consegui entender melhor como organizar, corrigir e melhorar o aplicativo Brasil de Ponta a Ponta.