# Exercício 13: Soma 5 números
# Escreva um algoritmo para ler 5 números inteiros e ao final da leitura escrever a soma total dos 5 números lidos.
#
num0 = 1
soma = 0

while num0 <= 5:
    soma = soma + num0      
    print(num0)             
    num0 = num0 + 1         

print("Soma total:", soma)