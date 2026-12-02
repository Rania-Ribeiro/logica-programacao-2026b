# Exercício 8: Positivo, Negativo ou Zero
#Ler um valor e escrever se é positivo, negativo ou zero.

num1 = float(input("Digite o primeiro numero: "))

if num1 > 0:
    print("O valor é positivo.")
elif num1 < 0:
    print("O valor é negativo.")
else:
    print("O valor é zero.")
