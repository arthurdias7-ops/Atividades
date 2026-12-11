
def verificar_pares(numeros):
    lista_pares = []

    for n in numeros:
        if n % 2 != 1:
            lista_pares += [n]

    return lista_pares


dados = []
qtd = int(input('Digite quantos números deseja adicionar: '))

contador = 0

while contador < qtd:
    valor = int(input('Insira um número: '))
    dados.append(valor)
    contador += 1

resultado = verificar_pares(dados)

print('Resultado dos números pares:', resultado)
