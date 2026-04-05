
def SpiralMatrix(matrix):
    n = len(matrix)
    m = len(matrix[0])
    top, bottom = 0, n-1
    left, right = 0, m-1
    result = []
    while top <= bottom and left <= right:
        # Top row
        for i in range(left, right+1):
            result.append(matrix[top][i])

        # Iska mtlb hai upper ke row to jo top hai
        # Ek niche
        top += 1

        # Right Column
        for i in range(top, bottom+1):
            result.append(matrix[i][right])

        # Iska mtlb hai right side column ko
        # ek piche lena
        right -= 1

        if top <= bottom:
            # right to left row
            for i in range(right, left-1, -1):
                result.append(matrix[bottom][i])

            # Iska mtlb hai bottom row ko
            # ek upper lena
            bottom -= 1

        if left <= right:
            # bottom to top colum
            for i in range(bottom, top-1, -1):
                result.append(matrix[i][left])
            # Iska mtlb hai left side ke column
            # ko ek increment krna
            left += 1
    return result

matrix = [[1, 2, 3, 4], 
          [5, 6, 7, 8], 
          [9, 10, 11, 12]]
print(SpiralMatrix(matrix))
