# Exercício 9: Maior de três valores
#Ler 3 valores (considere que não serão informados valores iguais) e escrever o maior deles.

num1 = float(input("Digite o primeiro numero: "))
num2 = float(input("Digite o segundo numero: "))
num3 = float(input("Digite o terceiro numero: "))

if num1 > num2 and num1 > num3:
    print("O maior valor é:", num1)
elif num2 > num1 and num2 > num3:
    print("O maior valor é:", num2)
else:
    print("O maior valor é:", num3)
