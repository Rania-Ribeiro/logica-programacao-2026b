# Exercício 15: Média aritmética
# Ler 20 valores, calcular e escrever a média aritmética desses valores lidos.

soma = 0
for i in range(20):
    valor = float(input("Digite um numero"))   # linha 6
    soma += valor
media = soma / 20
print(f"Média: {media}")