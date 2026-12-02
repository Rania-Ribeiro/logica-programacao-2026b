meuDinheiro = 10.0
compraChocolate = False

Valor_pao = float(input("Digite o valor do pão por unidade: "))
quantidade_pao = int (input("digite a quatidade de pão"))

valor_total = Valor_pao * quantidade_pao
troco = meuDinheiro - valor_total

if troco > 0:
    compraChocolate = True
    if compraChocolate == True:
        print(f"você comprpou {quantidade_pao} e sobraram {troco} reais que voce pode gastar com chocolate")
elif troco < 0:
    print(f"você não tem dinheiro suficiente para comprar {quantidade_pao} pães, que custam {valor_total} reais")
else:
    print(f"você comrpou {quantidade_pao} que custou {valor_total} e não sobrou dinheiro para o chocolate")