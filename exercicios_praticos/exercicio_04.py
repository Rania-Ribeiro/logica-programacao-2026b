#Exercício 4: Idade
#usando python, escreva um programa que peça o ano atual e o ano de seu nascimento. 
# A partir dessas informações, calcule a provável idade da pessoa e exiba na tela

print("=======================================")
idade = int(input("Digite o ano em que você nasceu:"))
ano_atual = int(input("Digite o ano atual:"))
print("=======================================")

ano_de_nacimento = ano_atual - idade

print(f"Você tem {ano_de_nacimento} anos")
print("=======================================")