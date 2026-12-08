print("um algoritimo que pede o valor de um item e aplica os descontos ou acrescimos de acordo com a forma de pagamento")
print()

valor = float(input("insira o valor do produto: "))

forma_pagamento = int(input("insira a forma de pagamento (1) a vista no pix ou dinheiro; (2) a vista no cartao; (3) parcelado ate 3 vezes; (4) parcelado em quatro vezs ou mais:"))

if forma_pagamento == 1:
    preco = (valor - 10)/100 * 100

elif forma_pagamento == 2:
    preco = (valor - 5)/100 * 100

elif forma_pagamento == 3:
    preco = valor

elif forma_pagamento == 4:
    preco = (valor + 15)/100 * 100

print(f"o preço final da compra é de R${preco:.2f}")





