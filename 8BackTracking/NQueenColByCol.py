



def isChecked(grid, row, col, n):
    
    #  Horizontal Check ki jarurat nahi
    
    # for i in range(n):
    #     if grid[i][col] == "Q":
    #         return  False
        

    # Vertical way
    for j in range(n):
        if grid[row][j] == "Q":
            return False
        

    # Diagonal right
    i = row + 1
    j = col - 1
    while i < n and j >= 0 :
        if grid[i][j] == 'Q':
            return False
        i += 1
        j -= 1
        
    # Diagonal left
    i = row - 1
    j = col - 1
    while i >= 0 and j >= 0 :
        if grid[i][j] == 'Q':
            return False
        i -= 1
        j -= 1
        
    return True

def solve(grid, col, n, res,temp):
    if col == n:
        res.append(temp.copy())
        return
    
    for row in range(n):
        if isChecked(grid, row, col, n):
            
            grid[row][col] = "Q"
            temp.append(row + 1) # 1-based indexing
            solve(grid, col + 1, n, res,temp)
            
            # Backtrack
            grid[row][col] = "."
            temp.pop()
            
    return res
    
def NQueen(n):
    grid = [ ['.'] * (n) for i in range(n)]
    temp = []
    res = []
    return solve(grid, 0, n, res, temp)
            
print(NQueen(4))