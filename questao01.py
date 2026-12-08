print("um algoritimo que calcula o valor do triplo do quadrado de um número e subtrai três unidades do resultado")
print()

numero = float(input("digite um número:"))
print

def calculo(numero):
    resultado = (numero ** 2) * 3 - 3
    return resultado

resultado = calculo(numero)

print(f"o resultado é igual a: {resultado}")