matriz = [
    [' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' '],
]
numAdd = 1

for num in range(4):
    for nums in range(5):
        matriz[num][nums] = numAdd
        numAdd += 1

print(matriz)

