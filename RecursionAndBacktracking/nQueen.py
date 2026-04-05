
def isPossible(grid,row,col,n):
    # row check 
    for i in range(n):
        if grid[row][i] == 'Q':
            return False
    
    # col check
    for j in range(n):
        if grid[j][col] == "Q":
            return False

    # left DiaGonal:
    i = row
    j = col
    while i >= 0 and j >= 0:
        if grid[i][j] == 'Q':
            return False
        i -= 1
        j -= 1

    # Right Diagoanl
    i = row
    j = col
    while i >= 0 and j < n:
        if grid[i][j] == 'Q':
            return False
        i -= 1
        j += 1
    return True

def solve(grid,row,n,ans):
    if row == n:
        ans.append([''.join(r) for r in grid])
        return 

    for col in range(n):
        if isPossible(grid,row,col,n):
            grid[row][col] = 'Q'
            solve(grid,row+1,n,ans)
            grid[row][col] = '.'

def solveNQueens(n) :
    grid = [['.']*n for _ in range(n)]
    n = len(grid)
    ans = []
    solve(grid,0,n,ans)
    return ans
print(solveNQueens(4))