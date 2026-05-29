# Explicação — Desafio 03 — Sistema de Multas

**Aluno:** _(seu nome)_
**Data:** _(data)_

---

## O que meu programa faz

O programa verifica a velocidade digitada pelo usuário e informa se o motorista está dentro do limite ou se recebeu multa. Dependendo da velocidade, o sistema mostra uma mensagem diferente.

Foi usado if, elif e else para fazer as verificações das condições.
---

## Resposta à Pergunta Obrigatória

> Por que usamos `elif` e não múltiplos `if` separados? Dê um exemplo concreto onde a diferença causaria um resultado errado.

Usamos elif porque apenas uma condição deve ser executada. Assim, quando uma condição é verdadeira, as outras não são verificadas.

Se usássemos vários if separados, mais de uma mensagem poderia aparecer ao mesmo tempo. Por exemplo, se a velocidade fosse 90 km/h, um if poderia informar “acima do limite” e outro também poderia aplicar uma multa incorretamente.
---

## Dificuldades encontradas

_(Opcional: o que foi difícil? O que você pesquisou para resolver?)_
