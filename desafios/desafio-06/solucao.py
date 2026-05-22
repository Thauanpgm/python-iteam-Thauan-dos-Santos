# Desafio 06 — Bio-Cadastro
# Aluno: (Thauan dos Santos Machado)
# Data:  (21/05/2026)

# ── Escreva sua solução abaixo ──────────────────────────────────────────────

equipe = []
while True:
    nome = input("Digite o nome do colaborador (ou 'sair'): ")

    if nome.lower() == "sair":
        break
    cargo = input("Digite seu cargo: ")

    colaborador = {
        "nome" : nome,
        "cargo" : cargo
    }

    equipe.append(colaborador)

for funcionario in equipe:
      print(f"Funcionário: {funcionario['nome']} | Cargo: {funcionario['cargo']}")

    