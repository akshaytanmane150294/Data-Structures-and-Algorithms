def solve(grid, i, j, dp, minCount):
    if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]):
        return float('inf') # return zero nhi kr skte, 
    
    if i == len(grid)-1 and j == len(grid[0])-1:
        return grid[i][j]
    
    if dp[i][j] != -1:
        return dp[i][j]
    
    down = solve(grid, i+1, j, dp, minCount)
    right = solve(grid, i, j+1, dp, minCount)
    
    dp[i][j] = grid[i][j] + min(down, right)
    
    return dp[i][j]
    
    
def minPathSum(grid):
    n = len(grid)
    m = len(grid[0])
    
    dp = [[-1]*(m) for _ in range(n)]
    minCount = [0]
    return solve(grid, 0, 0, dp, minCount)
print(minPathSum([[1,3,1],[1,5,1],[4,2,1]]))