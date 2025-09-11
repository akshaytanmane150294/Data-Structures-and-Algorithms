
# Transpose Matrix
def rotateImage(mat):
    n = len(mat)
    for i in range(n):
        for j in range(i, n):
            mat[i][j], mat[j][i] = mat[j][i], mat[i][j]
    print(mat)

    for r in range(n):
        left = 0
        right = n-1
        while left < right:
            mat[r][left], mat[r][right] = mat[r][right], mat[r][left]
            left += 1
            right -= 1
    print(mat)


mat = [[5, 1, 9, 11],
       [2, 4, 8, 10],
       [13, 3, 6, 7],
       [15, 14, 12, 16]]
print(rotateImage(mat))
