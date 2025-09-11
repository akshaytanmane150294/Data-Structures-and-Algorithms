

def matrixDiagonal(matrix):
    n = len(matrix)
    # res = 0
    val = 0
    for i in range(n):
        val += matrix[i][i]  # primary_matrix
        val += matrix[i][n-1-i]  # second_mat
    if n % 2 != 0:
        val -= matrix[n//2][n//2]
    return val


matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]
print(matrixDiagonal(matrix))
