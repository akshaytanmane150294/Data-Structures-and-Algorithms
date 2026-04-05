# Better Approach
def celebrityProblem(matrix):
    n = len(matrix)
    stk = []
    for i in range(n):
        stk.append(i)
    
    while len(stk) > 1:
        i = stk.pop()
        j = stk.pop()
        
        if matrix[i][j] == 0: # arr[i][j] == 0 eliminate j : arr[i][j] == 1 eliminate i
            stk.append(i)
        else:
            stk.append(j)
    
    cele = stk[-1]
    for i in range(n):
        if (i != cele) and (matrix[i][cele] == 0 or matrix[cele][i] == 1):
            return -1
    return cele 
# print(celebrityProblem([[1, 1], 
                        # [1, 1]]))

# Naive or Brute force Approach

def celebrity(mat):
    n = len(mat)
    indegree = [0]*n
    outdegree = [0]*n
    
    for i in range(n):
        for j in range(n):
            x = mat[i][j]
            
            outdegree[i] += x
            indegree[j] += x
    
    for i in range(n):
        if indegree[i] == n and outdegree[i] == 1:
            return i
    
    return -1
print(celebrity([[1, 1, 0],
           [0, 1, 0],
           [0, 1, 1]]))