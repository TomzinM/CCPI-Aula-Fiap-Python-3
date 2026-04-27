import random

n = int(input("Quantos alunos na sala?"))
notas = []
for i in range(n):
    notas.append(random.randint(1, 10) + 3)

media = 0

for nota in range(len(notas)):
    media += notas[nota]

media /= n
for aluno in range(len(notas)):
    if notas[aluno] == media:
        print(f"Aluno {aluno+1} esta da media.")
    elif notas[aluno] > media:
        print(f"Aluno {aluno+1} acima da media.")
    else:
        print(f"Aluno {aluno+1} abaixo da media.")

