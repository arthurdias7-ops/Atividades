

pessoas = {}
menores = {}
maiores = {}

quantidade = int(input("Quantas pessoas deseja cadastrar? "))

for i in range(quantidade):
    print(f"\nCadastro da pessoa {i + 1}")

    nome = input("Nome: ")
    idade = int(input("Idade: "))
    cpf = input("CPF: ")

    pessoas[cpf] = {
        "nome": nome,
        "idade": idade,
        "cpf": cpf
    }

for cpf, dados in pessoas.items():
    if dados["idade"] < 18:
        menores[cpf] = dados
    else:
        maiores[cpf] = dados

print("\nDicionário original:")
print(pessoas)

print("\nPessoas maiores de idade:")
print(maiores)

print("\nPessoas menores de idade:")
print(menores)
