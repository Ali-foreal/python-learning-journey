def matrix_3_3():
    matrix = []
    while len(matrix) < 3:
        row = []
        while len(row) < 3:
            number = int(input("say a number: "))
            row.append(number)
            
        matrix.append(row)
        for row in matrix:
            print(row)
    return ""
print(matrix_3_3())

def jam(matrix):
    javab = 0

    for i in range(3):
        javab += matrix[i][2 - i]

    return javab


matrix = matrix_3_3()

print("Matrix:")
for row in matrix:
    print(row)

print("Sum of secondary diagonal:", jam(matrix))