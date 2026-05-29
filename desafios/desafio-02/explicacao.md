# Explicação — Desafio 02 — Calculadora de IMC

**Aluno:** _(Thauan dos santos)_
**Data:** _(21/05/2026)_

---

## O que meu programa faz

O programa pede o peso e a altura do usuário, calcula o IMC e mostra o resultado na tela.

Foi usada uma fórmula matemática para calcular o índice de massa corporal e estruturas de condição para informar a classificação do IMC.
---

## Resposta à Pergunta Obrigatória

> Por que é necessário usar `float()` ao capturar peso e altura com `input()`? O que aconteceria se usássemos `int()` para a altura `1.75`?

Usamos float() porque peso e altura podem ter números decimais, como 70.5 ou 1.75.

Se usássemos int() para a altura 1.75, o programa daria erro, pois int() aceita apenas números inteiros.
---

## Dificuldades encontradas

_(Opcional: o que foi difícil? O que você pesquisou para resolver?)_
