def searchMatrix(matrix, target: int) -> bool:
    n = len(matrix)
    m = len(matrix[0])
    i = 0
    j = m-1
    
    while i <= n and 0 <= j:
        if matrix[i][j] > target:
            j -= 1
        elif matrix[i][j] < target:
            i += 1
        elif matrix[i][j] == target:
            return True
    return False
print(searchMatrix([[-5]], -5))