print("")
print("=== Sistema de Cadastro Simples ===")
print("")

# 1. Solicitar nome com validação, para evitar nome vazio se o usuário só apertar "Enter"
while True:
    nome = input("Nome: ").strip()
    if not nome:
        print("Nome não pode ser vazio.")
        continue
    break

# 2. Solicitar idade com validação
while True:
    try:
        idade = int(input("Idade: "))
        if idade <= 0:
            print("Idade deve ser maior que zero.")
            continue
        break
    except ValueError:
        print("Digite um número inteiro válido.")

# 3. Solicitar salário com validação
while True:
    try:
        salario = float(input("Salário: "))
        if salario <= 0:
            print("Salário deve ser maior que zero.")
            continue
        break
    except ValueError:
        print("Digite um número válido.")

# 4. Classificando a categoria por faixa salarial
if salario <= 2000:
    categoria = "Júnior"
elif salario <= 5000:
    categoria = "Pleno"
else:
    categoria = "Sênior"

# 5. Calculando o imposto
if salario <= 2259:
    imposto = 0.0
elif salario <= 2826:
    imposto = salario * 0.075
elif salario <= 3751:
    imposto = salario * 0.15
else:
    imposto = salario * 0.275

# 6. Resumo final
print("")
print("=" * 30)
print("=== RESUMO ===")
print("=" * 30)
print("")
print(f"Nome: {nome}")
print(f"Idade: {idade}")
print(f"Salário: R$ {salario:.2f}")
print(f"Categoria: {categoria}")
print(f"Imposto: R$ {imposto:.2f}")
print(f"Salário líquido: R$ {salario - imposto:.2f}")