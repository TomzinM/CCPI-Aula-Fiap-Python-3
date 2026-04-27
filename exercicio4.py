import random

n = int(input("Quantos numeros quer que esse array tenha?"))

array = []

for num in range(n):
    array.append(random.randint(1, 50))

sumTotal = 0

print(f"(adicionando {array})")

for nums in range(len(array)):
    sumTotal += array[nums]

print(sumTotal)