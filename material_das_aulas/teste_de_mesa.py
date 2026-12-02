# TESTE DE MESA
#
# O teste de mesa (ou dry run) é a técnica de simular manualmente a execução de um programa, 
# anotando o valor de cada variável passo a passo, para verificar se a lógica está correta 
# sem precisar rodar no computador. É muito usado para encontrar erros de lógica (que o com-
# pilador não pega).
#
# PASSO A PASSO 
#
#  1 - Escolha um conjunto de dados de entrada (valores concretos, não genéricos).
#  2 - Monte uma tabela com uma coluna para cada variável e uma coluna para a linha/comando executado.
#  3 - Execute linha por linha, manualmente, como se você fosse o computador:
#
#       Leia as entradas e atribua às variáveis.
#       Atualize os valores a cada atribuição ou operação.
#       Respeite a ordem e as condições (if, while, for).
#
#  4 - Anote cada mudança de valor na tabela.
#  5 - Compare o resultado final obtido na simulação com o resultado esperado.
#
#    Se divergir, volte ao código e corrija a lógica.
#
#    Dica: use pelo menos um caso normal, um caso de borda (ex.: zero, negativo, lista vazia) e, se possível, 
# um caso que force repetição (laço).

a = 5
b = 3
soma = a + b
media = soma / 2
print(media)

# Linha	    |     Comando	     |   a	 |   b	 |    soma	 |  media
#--------------------------------------------------------------------------
#    1      |  a = 5	         |   5	 |   –	 |     –	 |    –
#    2	    |  b = 3	         |   5	 |   3	 |     –	 |    –
#    3	    |  soma = a + b	     |   5	 |   3	 |     8	 |    –
#    4	    |  media = soma / 2	 |   5	 |   3	 |     8	 |   4.0
#
# 
# COMO FAZER UM TESTE DE MESA
#
# Seja o computador: não pule etapas nem "adivinhe" o resultado.
# Use valores pequenos para não se perder (ex.: n=3 em vez de n=1000).
# Teste casos de borda: zero, negativo, primeira e últimaÉ iteração do laço.
# Anote a condição do laço a cada iteração — é onde mais ocorrem erros (laço infinito, uma iteração a mais/menos).
# Confira o resultado final com o esperado; se não bater, o teste revelou um bug de lógica.
# Em listas/vetores, desenhe as posições e seus valores (índice → conteúdo).
#
#Resumo: teste de mesa = tabela + execução manual linha a linha + comparação com o esperado.
#E a forma mais eficaz de enxergar o que o computador realmente faz com o seu código.