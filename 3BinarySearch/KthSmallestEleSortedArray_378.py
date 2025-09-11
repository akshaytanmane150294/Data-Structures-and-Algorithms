
# last element to - del arr[-1]

# def kthSmallest(matrix, k):
#     n = len(matrix)
#     result = []
#     for i in range(n):
#         for j in range(len(matrix[i])):
#             result.append(matrix[i][j])
#             if len(result) > k:
#                 del result[-1]
#     return result.pop()


# matrix = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
# k = 8
# print(kthSmallest(matrix, k))

import bisect


def kthSmallest(matrix, target):
    def upperBound(matrix, mid):
        n = len(matrix)
        row = 0
        col = len(matrix) - 1
        count = 0
        while (row < n and col >= 0):
            if matrix[row][col] <= mid:
                count += col+1
                row += 1
            else:
                col -= 1
        return count

    n = len(matrix)
    left = matrix[0][0]
    right = matrix[n-1][n-1]
    while left < right:
        mid = left + (right-left)//2
        upperBound_index = upperBound(matrix, mid)
        if upperBound_index < target:
            left = mid+1
        else:
            right = mid
    return left


# matrix = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
# k = 8

matrix = [[-5]]
k = 1

print(kthSmallest(matrix, k))
