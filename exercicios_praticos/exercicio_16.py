# Exercício 16: Menor e maior valor
# Faça um programa que leia 100 números inteiros e no final, escreva o maior e o menor valor lido
#
maior = None
menor = None

for i in range(100):
    valor = int(input(f"Digite o {i+1}º número inteiro: "))

    if maior is None or valor > maior:
        maior = valor
    if menor is None or valor < menor:
        menor = valor

print(f"Maior valor: {maior}")
print(f"Menor valor: {menor}")