# Explicação — Desafio 10 — Projeto Final — Urna Eletrônica

**Aluno:** _(seu nome)_
**Data:** _(data)_

---

## O que meu programa faz

_(Meu programa simula uma urna eletrônica. Primeiro, ele cadastra os candidatos com número, nome e partido. Depois disso, o sistema mostra um menu onde o usuário pode votar digitando o número do candidato. O programa verifica se o número existe e registra o voto corretamente.)_

_(Também foi criada uma função para contar os votos e mostrar o resultado final da eleição. Ao finalizar a votação, o sistema informa quantos votos cada candidato recebeu e mostra o vencedor da eleição. Caso dois candidatos tenham a mesma quantidade de votos, o programa também consegue identificar um empate.)_

_(Além disso, utilizei estruturas como listas e dicionários para organizar os dados dos candidatos e dos votos, deixando o código mais limpo e fácil de atualizar.)_

---

## Resposta à Pergunta Obrigatória

> Responda às três perguntas abaixo (cada uma em um parágrafo):
1. Como a herança ou dicionários facilitaram o cadastro de candidatos na sua solução?

Os dicionários facilitaram muito o cadastro dos candidatos porque permitiram armazenar informações como número, nome e quantidade de votos de forma organizada. Assim, ficou mais fácil acessar e atualizar os dados durante a execução do programa sem precisar criar muitas variáveis separadas.

2. Como você garantiu que o voto permanecesse anônimo e seguro?

O voto permaneceu anônimo porque o sistema apenas contabiliza os votos, sem salvar o nome de quem votou. Cada voto é registrado somente na contagem total do candidato escolhido, garantindo mais privacidade e segurança durante a votação.

3. Qual foi o maior obstáculo técnico que você superou e como resolveu?

O maior obstáculo técnico foi conseguir validar corretamente os votos digitados pelo usuário. No início, o programa aceitava números inválidos e causava erros. Resolvi isso criando verificações para conferir se o número informado realmente pertence a um candidato cadastrado antes de registrar o voto.

_(Sua resposta aqui — use suas próprias palavras.)_

---

## Dificuldades encontradas

_(Opcional: o que foi difícil? O que você pesquisou para resolver?)_
