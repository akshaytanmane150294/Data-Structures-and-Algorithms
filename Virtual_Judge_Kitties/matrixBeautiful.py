
def matrixBeautiful():
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == 1:
                value = abs(2-i)+abs(2-j)
                return value


matrix = []
for i in range(5):
    matrix.append(list(map(int, input().split())))
print(matrixBeautiful())
