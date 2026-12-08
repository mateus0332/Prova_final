import csv

print("programa que realiza a leitura de um arquivo e apresenta a menor, a maior, e a média das alturas")
print()

with open("hw_25000.csv") as arquivo:
    leitor = csv.reader(arquivo)
    alturas = [float(linha[1]) for linha in leitor]


menor_altura = min(alturas) / 39.37
maior_altura = max(alturas) / 39.37
media_altura = sum(alturas) / len(alturas) / 39.37

print(f"a menor altura é {menor_altura:.2f}, a maior é {maior_altura:.2f}, a media é {media_altura:.2f}")





