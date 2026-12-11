
def soma_imposto():
    valor_produto = float(input('Digite o valor do produto: '))
    taxa_imposto = float(input('Digite a taxa do imposto (%): '))

    imposto = valor_produto * (taxa_imposto / 100)
    valor_total = valor_produto + imposto

    print('O valor do produto com imposto é: R$ {:.2f}'.format(valor_total))

soma_imposto()
