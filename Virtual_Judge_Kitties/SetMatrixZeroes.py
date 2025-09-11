def setMatrixZeroes(matrix):   
     
    m = len(matrix)
    n = len(matrix[0])
    zeroes = []
    
    for i in range(m):
        for j in range(n):
            if matrix[i][j] == 0:
                zeroes.append((i,j))

    for i, j in zeroes:
        for row in range(m):
            matrix[row][j] = 0

        for col in range(n):
            matrix[i][col] = 0
    return matrix
print(setMatrixZeroes([[1,1,1],[1,0,1],[1,1,1]]))


class Solution:
    def setZeroes(self, matrix) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        m = len(matrix)
        n = len(matrix[0])
        row = [False]*m
        col = [False]*n
    
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    row[i] = True
                    col[j] = True

        for i in range(m):       
            for j in range(n):
                if row[i] == True or col[j] == True:
                    matrix[i][j] = 0
                
        return matrix
                    

        