# Lista 01 — Questão 03: Ficha de Cadastro
# Aluno: Thauan dos Santos Machado
# Data:  (data)

# ── Enunciado ───────────────────────────────────────────────────────────────
# Solicite: nome completo, CPF (str), ano de nascimento (int), altura (float).
# O programa deve:
#   1. Calcular e exibir a idade em 2026.
#   2. Exibir todos os dados com f-string e tipos corretos.
#   3. Tratar com try/except o caso em que o ano não seja um número.
# Explique em comentário: por que float para altura e não int?

# ── Sua solução abaixo ──────────────────────────────────────────────────────

nome = input("Nome completo: ")
cpf = input("CPF: ")
altura = float(input("Altura(em metros): "))

try: 
    ano_nascimento = int(input("Ano de nascimento: "))

    idade = 2026 - ano_nascimento

    print(f"\nNome: {nome}")
    print(f"CPF: {cpf}")
    print(f"Ano de nascimento: {ano_nascimento}")
    print(f"Altura: {altura:.2f} m")
    print(f"Idade em 2026: {idade} anos")

except ValueError:
    print("Erro: o ano de nascimento deve ser um número inteiro.")

# Utiliza float para altura porque ela pode possuir casas decimais,
# como 1.75 m ou 1.68 m. O tipo int armazenaria apenas números inteiros,
# perdendo a parte decimal da medida.