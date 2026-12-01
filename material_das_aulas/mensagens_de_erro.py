# mensagens de erro são aliadas do programador e descreve o processo de criação de um programa:
#
#   1. Escrever o código-fonte
#   2. Compilar — verifica se está escrito corretamente e se funciona
#   3. Executar — se tudo estiver certo
#
#                                                          TIPOS DE ERROS
#
# 1 - Variável escrita errada / não declarada
#
# Declarou nome, mas usou name. A ferramenta avisa que a variável não foi declarada e que nome não foi inicializada.
#

idade = "Ana"
print(nome)   # errado: usei "name" em vez de "nome"

#
#
#  2 - Comando/função escrito incorretamente
#
#Escreveu printe em vez de print. A ferramenta informa que a função não foi declarada.
#
 idade = printe("Digite sua idade:")  # errado:usei printe em vez de print.
#
#
#  3 - Confusão entre linguagens (atribuição)
#
# Usou símbolo de atribuição de outra "meta-linguagem". A mensagem diz que a expressão lógica não faz sentido,
#  mas não diz claramente "você se confundiu". A correção cabe ao programador.
#
nome <- "Ana"   # sintaxe não permitida em Python
#
