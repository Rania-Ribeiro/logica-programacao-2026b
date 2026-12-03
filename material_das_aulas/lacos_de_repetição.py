# 
# LAÇOS DE REPETIÇÃO (LOOPS)
# 
#
# Laços de repetição são estruturas de controle que permitem
# executar um bloco de código VÁRIAS VEZES até que uma condição
# seja satisfeita. São fundamentais para evitar repetição manual
# de código e automatizar tarefas.
#
# Conheça as estruturas:
#
#   estrutura de repetição | descrição
#   -----------------------|------------------------------------
#     while                | executa um bloco ENQUANTO uma
#                          | condição for verdadeira
#     for                  | executa um bloco PARA CADA elemento
#                          | de uma sequência
#
# CONCEITOS IMPORTANTES:
#
#   conceito          | o que é
#   ------------------|----------------------------------------
#   condição de parada| evita loop infinito — sempre garanta
#                     | que ela será atingida
#   iteração          | cada execução (volta) do bloco
#   break             | encerra o laço imediatamente
#   continue          | pula para a próxima iteração, ignorando
#                     | o restante do bloco atual
#
# IMPORTANTE: o laço usa os MESMOS operadores relacionais e
# lógicos do if. A diferença é que o if decide UMA vez; o laço
# decide VÁRIAS vezes, repetindo enquanto a condição for True.
#
# CUIDADO: no while, se a condição NUNCA ficar falsa, o
# programa entra em LOOP INFINITO. Sempre altere algo dentro
# do laço para que a condição de parada seja atingida.
# ============================================================


# ---- Exemplo 1: while (repete ENQUANTO a condição for True) ----
# Conta de 1 até 5.
contador = 1                 # variável de controle
while contador <= 5:         # condição de parada: contador <= 5
    print(f"Iteração {contador}")
    contador = contador + 1  # ESSENCIAL: altera a variável para
                             # a condição de parada ser atingida
# Saída: Iteração 1 ... Iteração 5


# ---- Exemplo 2: for (repete PARA CADA elemento da sequência) ----
# Percorre uma lista de frutas.
frutas = ["maçã", "banana", "uva"]
for fruta in frutas:
    print(f"Fruta: {fruta}")
# Saída: Fruta: maçã / Fruta: banana / Fruta: uva


# ---- Exemplo 3: for com range (repetição por quantidade) ----
# range(1, 6) gera 1, 2, 3, 4, 5 (o 6 NÃO entra).
for numero in range(1, 6):
    print(f"Número: {numero}")


# ---- Exemplo 4: break (encerra o laço imediatamente) ----
# Para quando encontrar o número 3.
for numero in range(1, 11):
    if numero == 3:
        break                # sai do laço na hora
    print(f"Break -> {numero}")
# Saída: 1, 2 (para no 3, sem imprimir o 3)


# ---- Exemplo 5: continue (pula para a próxima iteração) ----
# Imprime só os números ímpares (pula os pares).
for numero in range(1, 6):
    if numero % 2 == 0:
        continue             # ignora o resto do bloco e vai
                             # para a próxima iteração
    print(f"Continue -> {numero}")
# Saída: 1, 3, 5


# ---- Exemplo 6: ligando com o exercício da padaria ----
# Repete a compra enquanto houver dinheiro sobrando.
meuDinheiro = 10.0
valor_pao = 1.50

while meuDinheiro >= valor_pao:   # condição de parada
    meuDinheiro = meuDinheiro - valor_pao
    print(f"Comprou 1 pão. Ainda tenho R$ {meuDinheiro:.2f}")

print(f"Acabou o dinheiro. Sobrou R$ {meuDinheiro:.2f}")

#   continue          | pula para a próxima i