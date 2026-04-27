import random

array = [
    [' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ']
]

for i in range(3):
    for n in range(4):
        array[i][n] = random.randint(1, 15)

print(array)