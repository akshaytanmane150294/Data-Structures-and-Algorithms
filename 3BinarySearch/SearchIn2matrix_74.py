def searchMatrix(matrix, target):
    # n = len(matrix)
    # row = 0
    # col = len(matrix[0])-1
    # while row < n and col >= 0:
    #     if matrix[row][col] < target:
    #         row += 1
    #     elif matrix[row][col] > target:
    #         col -= 1
    #     else:
    #         return True
    # return False
    n = len(matrix)
    m = len(matrix[0])
    start = 0
    end = m*n-1
    while start <= end:
        mid = end + (start-end) // 2
        if matrix[mid//m][mid % m] > target:
            end = mid - 1
        elif matrix[mid//m][mid % m] < target:
            start = mid + 1
        else:
            return True
    return False


matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
target = 2
print(searchMatrix(matrix, target))
