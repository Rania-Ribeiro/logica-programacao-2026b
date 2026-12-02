# Exercício 2: Média ponderada
# Imagine que seu professor deu 2 provas e 1 trabalho durante o semestre letivo.
# A primeira prova teve peso 2. A segunda prova teve peso 3. E o trabalho teve peso 4. 
# Agora que você é um programador, você deseja criar um programa que calcule a sua média nesse semestre. 
# Como seria este programa em pytrhon?

print("==================================================")
print("Calculando a media final do semetre letivo")
print("==================================================")

prova1 = float(input("Digite a nota da primeira prova: "))
prova2 = float(input("Digite a nota da segunda prova: "))
trabalho = float(input("Digite a nota do trabalho: "))

print("==================================================")

media_ponderada = (prova1 * 2 + prova2 * 3 + trabalho * 4) / (2 + 3 + 4)

print(f"Sua nota final é: {media_ponderada:.2f}")
print("==================================================")
