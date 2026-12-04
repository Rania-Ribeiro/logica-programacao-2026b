# Exercício 14: Quantidade negativos
# Ler 10 valores e escrever quantos desses valores lidos são NEGATIVOS.

quantidade_negativos = 0

for i in range(10):
    valor = float(input(f"Digite o {i+1}º valor: "))
    if valor < 0:
        quantidade_negativos += 1

print(f"Quantidade de valores negativos: {quantidade_negativos}")