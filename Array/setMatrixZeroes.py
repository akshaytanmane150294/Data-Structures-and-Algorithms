
from collections import deque
def setMatrixZeroes(matrix):
    m = len(matrix)
    n = len(matrix[0])
    zeroes = []
    
    for i in range(m):
        for j in range(n):
            if matrix[i][j] == 0:
                zeroes.append((i,j))
                
    for i,j in zeroes:
        for row in range(m):
            matrix[row][j] = 0
        for col in range(n):
            matrix[i][col] = 0
    return matrix       
print(setMatrixZeroes([[0,1,2,0],
                       [3,4,5,2],
                       [1,3,1,5]])) 
        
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


class Solution:
    def setZeroes(self, matrix) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        m = len(matrix)
        n = len(matrix[0])
        fir_row_zeros = any(matrix[0][j] == 0 for j in range(n))
        fir_col_zeros = any(matrix[i][0] == 0 for i in range(m))


        for i in range(1,m):
            for j in range(1,n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        for i in range(1,m):
            for j in range(1,n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0
        
        if fir_row_zeros:
            for j in range(n):
                matrix[0][j] = 0
        
        if fir_col_zeros:
            for i in range(m):
                matrix[i][0] = 0

        
                    

        