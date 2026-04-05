
def dfs(i,j,arr,expectedValue):
    n = len(arr)
    if i < 0 or j < 0 or i >= n or j >= n or arr[i][j] != expectedValue:
        return False
    
    # Found all value
    if expectedValue == n*n-1:
        return True
    
    # 8 Possible Moves
    found = (dfs(i+2,j-1,arr,expectedValue+1) or 
            dfs(i+2,j+1,arr,expectedValue+1) or
            dfs(i-2,j+1,arr,expectedValue+1) or 
            dfs(i-2,j-1,arr,expectedValue+1) or
            dfs(i-1,j+2,arr,expectedValue+1) or
            dfs(i-1,j-2,arr,expectedValue+1) or 
            dfs(i+1,j+2,arr,expectedValue+1) or 
            dfs(i+1,j-2,arr,expectedValue+1) )
    return found

def KnightTour(arr):
    return dfs(0,0,arr,0)
    

# print(KnightTour([[0,11,16,5,20],
#                   [17,4,19,10,15],
#                   [12,1,8,21,6],
#                   [3,18,23,14,9],
#                   [24,13,2,7,22]]))

print(KnightTour([[24,11,22,17,4],
                  [21,16,5,12,9],
                  [6,23,10,3,18],
                  [15,20,1,8,13],
                  [0,7,14,19,2]]))
    