import random
import string

letra = []

n = int(input("Quantas letras?"))

for i in range(n):
    letra.append(random.choice(string.ascii_letters))

inverso = []

for i in range(len(letra) - 1, -1, -1):
    inverso.append(letra[i])

print(letra, inverso)
