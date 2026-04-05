

def spiralMatrixtwo(n):
    right = bottom = n-1
    left = top = 0
    num = 1
    matrix =[[0]*n for _ in range(n)]
    
    while top <= bottom and left <= right:
        
        # Left to Right, Top row
        for i in range(left, right+1):
            matrix[top][i] = num
            num+=1
        top += 1
        
        # Top to Bottom, Right Column
        for i in range(top, bottom+1):
            matrix[i][right] = num
            num+=1
        right -= 1
        
        # Botttom to Top, left column
        if left <= right:
            for i in range(right, left-1, -1):
                matrix[bottom][i] = num
                num+=1
            bottom -= 1
        
        # Right to left, bottom row
        if top <= bottom:
            for i in range(bottom, top-1, -1):
                matrix[i][left] = num
                num+=1
            left += 1
    return matrix
            
print(spiralMatrixtwo(3))