#Exercício 6: Maior valor
#Ler dois valores (considere que não serão lidos valores iguais) e escrever o maior deles.

num1 = float(input("Digite o primeiro numero: "))
num2 = float(input("Digite o segundo numero: "))

if num1 > num2:
    print("O maior valor é:", num1)
elif num2 > num1:
    print("O maior valor é:", num2)
else:
    print("Os valores são iguais.")