# Exercício 7: Ordem crescente
#Ler dois valores (considere que não serão lidos valores iguais) e escrevê-los em ordem crescente.

num1 = float(input("Digite o primeiro numero: "))
num2 = float(input("Digite o segundo numero: "))

if num1 > num2:
    print( num2, num1)
else:
    print( num1, num2)
