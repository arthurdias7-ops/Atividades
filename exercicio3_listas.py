

palavras = []

quantidade = int(input("Quantas palavras deseja inserir? "))

for i in range(quantidade):
    palavra = input("Digite uma palavra: ")
    palavras.append(palavra)

maior = palavras[0]

for palavra in palavras:
    if len(palavra) > len(maior):
        maior = palavra

print("A palavra com maior número de caracteres é:", maior)
print("Quantidade de caracteres:", len(maior))
