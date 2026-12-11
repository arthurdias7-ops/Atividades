
def calcula_area_circulo():
    raio = float(input("Informe o raio do círculo: "))
    area = 3.14 * (raio ** 2)
    return area


def calcula_area_triangulo():
    base = float(input("Informe a base do triângulo: "))
    altura = float(input("Informe a altura do triângulo: "))
    area = (base * altura) / 2
    return area


def calcula_area_retangulo():
    base = float(input("Informe a base do retângulo: "))
    altura = float(input("Informe a altura do retângulo: "))
    area = base * altura
    return area


print("CÁLCULO DAS ÁREAS DE FIGURAS GEOMÉTRICAS")
print("1 - Círculo")
print("2 - Triângulo")
print("3 - Retângulo")

opcao = int(input("Qual figura deseja calcular a área? "))

if opcao == 1:
    resultado = calcula_area_circulo()
    print("A área do círculo é:", resultado)

elif opcao == 2:
    resultado = calcula_area_triangulo()
    print("A área do triângulo é:", resultado)

elif opcao == 3:
    resultado = calcula_area_retangulo()
    print("A área do retângulo é:", resultado)
