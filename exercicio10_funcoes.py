
def calcular_valor():
    preco = float(input('Informe o preço do produto: '))
    imposto_percentual = float(input('Informe a porcentagem do imposto: '))

    valor_imposto = (preco * imposto_percentual) / 100
    preco_com_imposto = preco + valor_imposto

    print('Preço final com imposto: R$ {:.2f}'.format(preco_com_imposto))


calcular_valor()





