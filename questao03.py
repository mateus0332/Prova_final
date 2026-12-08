numeros = []

print("um algoritimo que pede 12 numeros e apresenta todos menos o primeiro e o ultimo")
print()


for i in range(12):
    numero = float(input(f"digite o numero {i + 1}: "))
    numeros.append(numero)

numeros.sort()

numeros.remove(numeros[0])
numeros.remove(numeros[-1])

print("os numeros sao: ", numeros)
print()