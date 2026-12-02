
# DESVIO CONDICIONAL
# ============================================================
#
# O desvio condicional é o "SE" da programação: ele permite que
# o programa ESCOLHA UM CAMINHO entre vários, conforme uma
# condição seja VERDADEIRA (True) ou FALSA (False).
#
# Sem ele, o programa executaria tudo em linha reta, de cima
# para baixo. Com ele, alguns comandos só rodam SE a condição
# for válida.
#
# A condição é montada com os OPERADORES RELACIONAIS (==, !=,
# <, >, <=, >=) e/ou LÓGICOS (and, or, not), que devolvem
# sempre True ou False. É esse resultado que alimenta o if.
#
# Conheça as palavras-chave:
#
#   palavra | descrição    | quando executa
#   --------|--------------|--------------------------------
#     if    | "Se"         | quando a condição é True
#     elif  | "Senão, se"  | quando o if falhou e esta é True
#     else  | "Senão"      | quando NENHUMA anterior foi True
#
# IMPORTANTE: só UM caminho é executado. O programa testa de
# cima para baixo e PARA no primeiro que der True.
#
# CUIDADO: a indentação (os espaços no começo da linha) é
# obrigatória em Python. É ela que mostra o que está DENTRO
# de cada bloco do if/elif/else.
#
# LIGAÇÃO COM A AULA ANTERIOR:
#   operadores relacionais -> produzem True/False
#   desvio condicional      -> usa esse True/False para decidir o caminho do programa.
#
# ---- Entradas / estado inicial ----
meuDinheiro = 10.0          # quanto dinheiro eu tenho (float)
compraChocolate = False     # flag: começa False, vira True se sobrar troco

# ---- Entrada de dados do usuário ----
valor_pao = float(input("Digite o valor do pão por unidade: "))
quantidade_pao = int(input("Digite a quantidade de pão: "))

# ---- Cálculos ----
valor_total = valor_pao * quantidade_pao   # preço total da compra
troco = meuDinheiro - valor_total          # quanto sobra (ou falta)

# ---- Desvio condicional ----
# Caso 1: sobrou troco -> pode comprar chocolate
if troco > 0:
    compraChocolate = True
    # if aninhado: confirma a flag (sempre True aqui, mas mostra a ideia)
    if compraChocolate == True:
        print(f"Você comprou {quantidade_pao} pães e sobraram {troco} reais que você pode gastar com chocolate")

# Caso 2: faltou dinheiro -> não dá para comprar
elif troco < 0:
    print(f"Você não tem dinheiro suficiente para comprar {quantidade_pao} pães, que custam {valor_total} reais")

# Caso 3: troco exatamente zero -> comprou, mas sem chocolate
else:
    print(f"Você comprou {quantidade_pao} pães que custou {valor_total} e não sobrou dinheiro para o chocolate")
