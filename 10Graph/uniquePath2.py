
#### BackTracking when all path ##

# def validcheck(grid, i, j):
#     return i >= 0 and j >= 0 and i < len(grid) and j < len(grid[0]) and grid[i][j] != 1

# def solve(grid, i, j, ans, out):
#     if i == len(grid)-1 and j == len(grid[0])-1:
#         ans.append(out.copy())
#         return
    
#     directions = [(1, 0,'down'), (0, 1,'right')]
#     for dr, dc, dir in directions:
#         newdr = dr + i
#         newdc = dc + j
#         if validcheck(grid, newdr, newdc):
#             out.append(dir)
#             solve(grid, newdr, newdc, ans, out)
#             out.pop()
#     return ans
    

# def uniquePath2(grid):
#     n = len(grid)
#     m = len(grid[0])
#     ans = []
#     out = []
#     return solve(grid, 0, 0, ans, out)
# print(uniquePath2([[0,1],[0,0]]))
    


#### DP For count ####
def solve(grid, i, j, dp, minCount):
    if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]) or grid[i][j] == 1:
        return 0
    
    if i == len(grid)-1 and j == len(grid[0])-1:
        return 1
    
    if dp[i][j] != -1:
        return dp[i][j]
    
    down = solve(grid, i+1, j, dp, minCount)
    right = solve(grid, i, j+1, dp, minCount)
    
    dp[i][j] = down + right
    
    return dp[i][j]
    
    
def uniquePath2dp(grid):
    n = len(grid)
    m = len(grid[0])
    
    dp = [[-1]*(m) for _ in range(n)]
    minCount = [0]
    return solve(grid, 0, 0, dp, minCount)
print(uniquePath2dp([[0,0,0],[0,1,0],[0,0,0]]))
    

