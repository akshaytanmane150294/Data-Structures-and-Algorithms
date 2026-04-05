
def isSolve(x, y, n):
    if x == n-1 and y == n-1:
        return True

def isValid(i, j, n, grid):
    if i >= 0 and j >=0 and i < n and j < n and grid[i][j] == 1:
        return True 

def solve(x,y,grid, n, res, path, choices):
    if isSolve(x,y,n):
        res.append(''.join(path))
        return
    
    for dir, dx, dy in choices:
        newdx = dx + x
        newdy = dy + y
        if isValid(newdx, newdy, n ,grid):
            grid[x][y] = 0
            path.append(dir)
            solve(newdx, newdy, grid, n, res, path, choices)
            grid[x][y] = 1
            path.pop()
    return res

def RatinMaze(grid):
    res = []
    path = []
    n = len(grid)
    choices = [("U",-1,0),
               ("D",1,0),
               ("L",0,-1),
               ("R",0,1)]
    if grid[0][0] == 1:
        return solve(0, 0, grid, n, res, path, choices)

print(RatinMaze([[1, 0, 0, 0], 
                 [1, 1, 0, 1], 
                 [1, 1, 0, 0], 
                 [0, 1, 1, 1]]))