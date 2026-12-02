# Exercício 3: Área do triângulo
#  Utilizabdo python, escreva um programa que leia 2 valores: lado e altura. Após, 
# calcule a área do triângulo, sabendo que a fórmula é área = (base * altura) / 2

print("==================================================")
lado = float(input("Digite o valor do lado do triângulo: "))
altura = float(input("Digite o valor da altura do triângulo: "))
print("==================================================")

area = (lado * altura) / 2
print(f"A área do triângulo é: {area}")
print("==================================================")