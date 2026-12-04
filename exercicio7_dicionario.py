
principal = {}
backup = {}

while True:
    chave = input("Digite uma chave (ou 'fim' para encerrar): ")

    if chave.lower() == "fim":
        break

    valor = input("Digite o valor: ")

    principal[chave] = valor
    backup[chave] = valor

    if len(principal) == 5:
        print("\nDados do dicionário principal:")
        
        for chave, valor in principal.items():
            print(f"{chave}: {valor}")

        principal.clear()

print("\nDicionário de backup:")
for chave, valor in backup.items():
    print(f"{chave}: {valor}")

print("\nDados restantes no dicionário principal:")
for chave, valor in principal.items():
    print(f"{chave}: {valor}")
    
