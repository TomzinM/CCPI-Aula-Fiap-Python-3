array1 = [
    [2, 5, -1],
    [4, 0, 14]
]

array2 = [
    [-3, 4, 10],
    [9, 12, -5]
]

array = []
subarray = []

for i in range(2):
    for n in range(3):
        arrayValue = array1[i][n] + array2[i][n]
        subarray.append(arrayValue)
    array.append(subarray)
    subarray = []

print(array)