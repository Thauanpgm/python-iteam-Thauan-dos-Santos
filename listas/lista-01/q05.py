# Lista 01 — Questão 05: Encontre o Bug
# Aluno: Thauan dos Santos
# Data:  (data)

# ── Enunciado ───────────────────────────────────────────────────────────────
# O código abaixo tem um bug lógico — executa sem erros, mas produz resultado errado.
# Copie o código no arquivo, identifique o bug, corrija-o e explique em comentário.
# 
#   def maior_nota(notas):
#       maior = 0
#       for nota in notas:
#           if nota > maior:
#               maior == nota  # bug aqui
#       return maior
#   print(maior_nota([7.5, 9.0, 6.0, 8.5]))

# ── Sua solução abaixo ──────────────────────────────────────────────────────

def maior_nota(notas):
    maior = 0
    for nota in notas:
        if nota > maior:
            maior = nota # correção do bug
    return maior
print(maior_nota([7.5,9.0,6.0,8.5]))

# O bug estava na linha "maior == nota".
# O operador "==" apenas compara valores e retorna True ou False,
# mas não altera a variável. Para atualizar o valor de "maior",
# deve-se usar o operador de atribuição "=".
# Assim, sempre que uma nota maior for encontrada, ela será armazenada
# na variável "maior". O resultado correto para a lista é 9.0.