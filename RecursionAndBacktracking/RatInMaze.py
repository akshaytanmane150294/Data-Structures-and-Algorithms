

def dfs(grid,i,j,ans,string):
    if i < 0 or j < 0 or i >= len(grid) or j >= len(grid):
        return False
    
    if grid[i][j] == 0:
        return False
    
    if i ==  len(grid) - 1 and j == len(grid)-1:
        ans.append(string)
        return True
    
    temp = grid[i][j]
    grid[i][j] = 0
    
    # Try all Direction sutable for Find all possible directions
    dfs(grid,i+1,j,ans,string+'D')
    dfs(grid,i-1,j,ans,string+'U')
    dfs(grid,i,j+1,ans,string+'R') 
    dfs(grid,i,j-1,ans,string+'L') 
    
    # Backtrack
    grid[i][j] = temp
    return True


def RatInMaze(grid):
    n = len(grid)
    m = len(grid[0])
    ans = []
    
    dfs(grid,0,0,ans,"")
    return sorted(ans) if ans else []
print(RatInMaze([[1, 0, 0, 0], 
                 [1, 1, 0, 1], 
                 [1, 1, 0, 0], 
                 [0, 1, 1, 1]]))