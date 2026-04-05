def solve(i, j, grid, dp):
    if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]) or grid[i][j] == 0:
        return 1
    
    if grid[i][j] == 1:
        return 0
    
    if dp[i][j] != 0:
        return dp[i][j]
    
              

def islandPerimeter(grid):
    n = len(grid)
    m = len(grid[0])
    directions = [(1,0),(-1,0),(0,1),(0,1)]
    
    perimeter = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 1:
                for dr, dc in directions:
                    newr = dr+i
                    newc = dc+j
                    # agar boundary ya water mila
                    if newr < 0 or newc < 0 or newr >= n or newc >= m or grid[newr][newc] == 0:
                        perimeter += 1
    return perimeter
print(islandPerimeter([[0,1,0,0],
                       [1,1,1,0],
                       [0,1,0,0],
                       [1,1,0,0]]))