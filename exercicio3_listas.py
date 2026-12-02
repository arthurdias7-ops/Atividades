
palavras = []

for i in range(5):
    palavra = input("Digite uma palavra: ")
    palavras.append(palavra)

maior = palavras[0]

for palavra in palavras:
    if len(palavra) > len(maior):
        maior = palavra

print("Lista de palavras:", palavras)
print("A maior palavra é:", maior)
print("Quantidade de caracteres:", len(maior))