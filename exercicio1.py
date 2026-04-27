import random

n = int(input("Quantos numeros quer que esse array tenha?"))

array = []

for num in range(n):
    array.append(random.randint(1, 150))

print(array)