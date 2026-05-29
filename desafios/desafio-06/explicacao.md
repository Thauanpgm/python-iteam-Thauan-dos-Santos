# Explicação — Desafio 06 — Bio-Cadastro

**Aluno:** _(seu nome)_
**Data:** _(data)_

---

## O que meu programa faz
# Explicação

O programa usa uma lista para armazenar vários colaboradores e um dicionário para guardar as informações de cada um, como nome e cargo.

O `while True` permite cadastrar funcionários até o usuário digitar `"sair"`. Depois, o `for` percorre a lista e mostra todos os colaboradores cadastrados.

---

## Resposta à Pergunta Obrigatória

> Por que usamos um **dicionário** para cada funcionário e não uma lista com dois itens como `["Ricardo", "Dev"]`? Qual é a desvantagem de `funcionario[0]` comparado a `funcionario["nome"]`?

# Explicação

Usamos um dicionário porque ele deixa o código mais organizado e fácil de entender. Com `funcionario["nome"]`, fica claro que estamos acessando o nome do funcionário.

Já em uma lista como `funcionario[0]`, precisamos decorar que a posição 0 é o nome e a posição 1 é o cargo. Isso pode causar confusão e erros, principalmente em projetos maiores.


---

## Dificuldades encontradas

_(Opcional: o que foi difícil? O que você pesquisou para resolver?)_
