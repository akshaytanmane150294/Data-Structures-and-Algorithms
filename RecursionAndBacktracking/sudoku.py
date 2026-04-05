

def isPossible(grid,row,col,dig):
    # Horizontal check
    for i in range(len(grid)):
        if grid[row][i] == dig:
            return False
    
    # Vertical Check
    for j in range(len(grid)):
        if grid[j][col] == dig:
            return False
    
    # In Grid Check 3*3
    sr = (row//3)*3
    sc = (col//3)*3
    # sr+2 hota hai but range fun 
    for i in range(sr,sr+3):
        for j in range(sc,sc+3):
            if grid[i][j] == dig:
                return False
    return True   

def solve(grid,row,col):
    if row == 9:
       return True
   
    nextrow = row
    nextcol = col+1
    if nextcol == 9:
        nextrow = nextrow + 1
        nextcol = 0
        
    if grid[row][col] != '.':
        return solve(grid,nextrow,nextcol)
    
    for dig in range(1,10):
        if isPossible(grid,row,col,str(dig)):
            grid[row][col] = str(dig)
            if solve(grid, nextrow, nextcol):
                return True
            grid[row][col] = '.'
    return False
        

def sudoku(grid):
    n = len(grid)
    ans = []
    solve(grid,0,0)
    return grid


# print(sudoku(
#     [["5","3",".",".","7",".",".",".","."],
#      ["6",".",".","1","9","5",".",".","."],
#      [".","9","8",".",".",".",".","6","."],
#      ["8",".",".",".","6",".",".",".","3"],
#      ["4",".",".","8",".","3",".",".","1"],
#      ["7",".",".",".","2",".",".",".","6"],
#      [".","6",".",".",".",".","2","8","."],
#      [".",".",".","4","1","9",".",".","5"],
#      [".",".",".",".","8",".",".","7","9"]]
# ))



def SudokuHashway(grid):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    
    for i in range(9):
        for j in range(9):
            if grid[i][j] != '.':
                val = grid[i][j]
                rows[i].add(val)
                cols[j].add(val)
                boxes[(i//3)*3+(j//3)].add(val)
    
    # isPossible 
    def isPossible2(row,col,dig):
        box_index = (row//3)*3+(col//3)
        if dig in rows[row] or dig in cols[col] or dig in boxes[box_index]:
            return False
        return True
    
    # Optimized Way Sudoku
    def solve(row,col):
        if row == 9:
            return True
        nextrow = row
        nextcol = col+1
        if nextcol == 9:
            nextrow = nextrow+1
            nextcol = 0
            
        if grid[row][col] != '.':
            return solve(grid,nextrow,nextcol)
        
        for d in range(1,10):
            dig = str(d)
            if isPossible2(row,col,dig):
                grid[row][col] = dig
                rows[row].add(dig)
                cols[col].add(dig)
                boxes[(row//3)*3+(col//3)].add(dig)
                
                if solve(nextrow,nextcol):
                    return True
                
                # BackTracking
                grid[row][col] = '.'
                rows[row].remove(dig)
                cols[col].remove(dig)
                boxes[(row//3)*3+(col//3)].remove(dig)
        return False   
    solve(grid,0,0)
    return grid
    
print(SudokuHashway(
    [["5","3",".",".","7",".",".",".","."],
     ["6",".",".","1","9","5",".",".","."],
     [".","9","8",".",".",".",".","6","."],
     ["8",".",".",".","6",".",".",".","3"],
     ["4",".",".","8",".","3",".",".","1"],
     ["7",".",".",".","2",".",".",".","6"],
     [".","6",".",".",".",".","2","8","."],
     [".",".",".","4","1","9",".",".","5"],
     [".",".",".",".","8",".",".","7","9"]]
))