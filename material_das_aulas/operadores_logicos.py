# OPERADORES LOGICOS
# 
# Operadores lógicos são símbolos usados para combinar ou modificar condições (expressões que resultam em verdadeiro ou falso).
#  São fundamentais em programação, matemática discreta e eletrônica digital.
# 
#              operador     | simbolo   |     descrição
#          ----------------------------------------------------------------------------------------
#                and        |    &&     |    Verifica se ambas as condições são verdadeiras 
#                or         |    ||     |    Verifica se pelo menos uma das condições é verdadeira
#                not        |    !      |    verifica se a condição é falsa (negação)

nome1 = "João"
idade1 = 20
tem_carteira1 = True

print("============================")
# DEMONSTRAÇÃO DO OPERADOR AND
if idade1 >= 18 and tem_carteira1:
    print(f"{nome1} pode dirigir")

# DEMONSTRAÇÃO DO OPERADOR OR
if idade1 < 18 or not tem_carteira1:
    print(f"{nome1} não pode dirigir")

# DEMONSTRAÇÃO DO OPERADOR NOT
esta_logado = False
if not esta_logado:
    print(f"{nome1} não está logado")
print("============================")