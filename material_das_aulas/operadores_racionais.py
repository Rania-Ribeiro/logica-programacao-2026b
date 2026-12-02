# OPERADORES RELACIONAIS 
#
# Os operadores relacionais são aqueles que permitem a comparação entre dois valores 
#a fim de saber se esta comparação é verdadeira ou falsa. Conheça alguns operadores:
#
#              operador    |     descrição
#       ---------------------------------------------
#                ==        |       igual a
#                !=        |       diferente de 
#                <         |       menor que
#                >         |       maior que
#                <=        |       menor ou igual a
#                >=        |       maior ou igual a

numero1 = 3
numero2 = 5
numero3 = 8
numero4 = 8

relacao1 = numero1 == numero2
relacao2 = numero3 != numero4
relacao3 = numero1 < numero2
relacao4 = numero3 > numero4
relacao5 = numero1 <= numero2
relacao6 = numero3 >= numero4

print("===================================================================================================")
print(f" {numero1} == {numero2} é {relacao1}    |  foi verificado se os dois numeros são iguais")
print(f" {numero3} != {numero4} é {relacao2}    |  foi verificado se os dois numeros são diferentes")
print(f" {numero1} < {numero2} é {relacao3}      |  foi verificado se o primeiro numero é menor que o segundo")
print(f" {numero3} > {numero4} é {relacao4}     |  foi verificado se o primeiro numero é maior que o segundo")
print(f" {numero1} <= {numero2} é {relacao5}     |  foi verificado se o primeiro numero é menor ou igual ao segundo")
print(f" {numero3} >= {numero4} é {relacao6}     |  foi verificado se o primeiro numero é maior ou igual ao segundo")
print("===================================================================================================")
 