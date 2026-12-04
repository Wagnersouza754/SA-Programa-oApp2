RELATÓRIO DE ERROS - BRASIL DE PONTA A PONTA

1. ERRO: CÓDIGO DUPLICADO

O maior erro que eu tive foi o arquivo index.html estar duplicado.

Quando eu fui colar, acabou ficando dois códigos completos dentro do mesmo arquivo. Ou seja, tinha duas vezes a estrutura toda, duas vezes as abas de Motoristas, Passageiros, Corrida, Mapa e Histórico.

Isso fez o navegador se confundir. Ele só lia o primeiro código e ignorava o segundo, ou misturava os dois.

Por causa disso, alguns botões não funcionavam, algumas abas não trocavam, e o botão de Limpar Tudo sumia, porque em uma das versões ele nem existia.

Também ficou uma versão com título maior e outra com título menor, deixando a tela toda diferente.

Outro problema foi que ficaram dois campos com o mesmo nome. Por exemplo, dois campos de nome do motorista, duas placas, dois carros. O sistema só enxergava o primeiro e ignorava o segundo, então se eu digitasse no segundo, não acontecia nada.

Como corrigi: apaguei a segunda cópia inteira e deixei só um código completo, do começo até o fim. Deixei a versão mais completa, que tinha o botão de Limpar Tudo, e deixei todos os títulos do mesmo tamanho. Depois disso cada campo ficou único e o sistema passou a saber qual campo ele tinha que ler.

2. ERRO: O ENTER NÃO FUNCIONAVA NA VALIDAÇÃO DOS CAMPOS

O segundo erro foi o ENTER não funcionar.

Quando eu digitava o nome, a placa e o carro e apertava ENTER, não acontecia nada. Só funcionava se eu clicasse com o mouse no botão de Cadastrar.

Às vezes, quando apertava ENTER, a página até recarregava e apagava tudo que eu tinha digitado.

Isso aconteceu porque o meu sistema só estava preparado para o clique do mouse. Ele não estava preparado para ouvir o teclado.

A validação só estava ligada no botão. Então, se eu apertasse ENTER, a validação nem era chamada, porque a função de cadastrar nem era chamada.

Por causa disso, a validação de campo vazio, placa inválida e placa duplicada não aparecia quando eu usava o ENTER. Só aparecia quando eu clicava.

Como corrigi: fiz o sistema escutar também a tecla ENTER. Agora, tanto faz clicar no botão ou apertar ENTER, o sistema chama a mesma função e faz a mesma validação.

Agora, quando eu aperto ENTER ou clico em Cadastrar, o sistema verifica tudo igual:

Se o nome estiver vazio, ele barra e avisa para digitar o nome.
Se o carro estiver vazio, ele barra e avisa para digitar o carro.
Se a placa estiver inválida, ele barra e avisa para usar o formato certo.
Se a placa já estiver cadastrada, ele barra e avisa que já existe.

Só depois de passar em todas essas verificações é que o motorista é cadastrado e aparece na lista.

3. COMO OS DOIS ERROS ESTAVAM LIGADOS

Os dois erros estavam ligados.

Como o código estava duplicado, tinha dois formulários iguais na tela, mas só o primeiro era validado. Se eu digitasse no segundo formulário e apertasse ENTER, não acontecia nada, porque o sistema estava olhando só para o primeiro.

Depois que tirei a duplicação e arrumei o ENTER, o sistema passou a funcionar dos dois jeitos: clicando ou apertando ENTER, e a validação passou a funcionar sempre.

4. O QUE EU APRENDI

Aprendi que não pode ter campo repetido no sistema, porque o sistema só enxerga o primeiro e ignora o resto.

Aprendi que o ENTER não funciona sozinho se o sistema não estiver preparado para ele. É preciso fazer o sistema escutar o teclado, não só o clique do mouse.

Aprendi que a validação tem que estar na função principal, não só no botão. Assim, tanto o clique quanto o ENTER usam a mesma validação.

E aprendi que sempre preciso conferir se não colei o código duas vezes no mesmo arquivo antes de testar, porque isso bagunça tudo.