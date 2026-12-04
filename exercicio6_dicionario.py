
agenda = {}

while True:
    cpf = input("Digite o CPF (ou 'fim' para encerrar): ")

    if cpf.lower() == "fim":
        break

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    telefone = input("Digite o telefone: ")

    agenda[cpf] = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    }

print("\nAGENDA")

for cpf, dados in agenda.items():
    print(f"{cpf}: {dados['nome']}-{dados['idade']}-{dados['telefone']}")
