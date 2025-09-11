# This algorithm is used to find the shortest path
# for "Every pair of vertices",
# negative edges are allowed


def floydWarshall(matrix):
    n = len(matrix)
    inf = float('inf')
    for i in range(n):
        for j in range(n):
            if matrix[i][j] == -1:
                matrix[i][j] = inf
            if i == j:
                matrix[i][j] = 0

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if matrix[i][j] > matrix[i][k] + matrix[k][j]:
                    matrix[i][j] = matrix[i][k] + matrix[k][j]

    for i in range(n):
        for j in range(n):
            if matrix[i][j] == inf:
                matrix[i][j] = -1


v = 4
matrix = [[-1]*v for _ in range(v)]
matrix[0][1] = 2
matrix[1][0] = 1
matrix[1][2] = 3
matrix[3][0] = 3
matrix[3][1] = 5
matrix[3][2] = 4

floydWarshall(matrix)
for row in matrix:
    print(" ".join(map(str, row)))
