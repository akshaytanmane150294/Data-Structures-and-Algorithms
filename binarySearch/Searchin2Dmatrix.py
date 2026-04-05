


def searchinMatrix(matrix, target):
    n = len(matrix)
    m = len(matrix[0])
    i = 0
    j = m-1
    
    while i >= 0 and i < n and j >= 0 and j < m:
        if matrix[i][j] == target:
            return True
        elif matrix[i][j] > target:
            j -= 1
        else:
            i += 1
    return False

print(searchinMatrix([[1,3,5,7],[10,11,16,20],[23,30,34,60]], 16))