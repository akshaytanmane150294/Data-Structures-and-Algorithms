
def isValid(board, row, col, dig):
    #  Vertically
    for j in range(len(board)):
        if board[row][j] == dig:
            return False

    # Horizontally
    for k in range(len(board)):
        if board[k][col] == dig:
            return False

    # Grid
    
    # srow = row - row % 3
    # scol = col - col % 3
    
    srow = (row//3)* 3
    scol = (col//3)* 3
    for i in range(srow, srow+3):
        for j in range(scol, scol+3):
            if board[i][j] == dig:
                return False

    return True


def sudokuSolver(board, row=0, col=0):
    if row == 9:
        return True

    nextRow = row
    nextCol = col+1
    if nextCol == 9:
        nextRow = row+1
        nextCol = 0

    if board[row][col] != '.':
        return sudokuSolver(board, nextRow, nextCol)

    for ondDig in range(1, 10):
        dig = str(ondDig)
        if isValid(board, row, col, dig):
            board[row][col] = dig
            if sudokuSolver(board, nextRow, nextCol):
                return True
            board[row][col] = '.'
    return False


board = [["5", "3", ".", ".", "7", ".", ".", ".", "."],
         ["6", ".", ".", "1", "9", "5", ".", ".", "."],
         [".", "9", "8", ".", ".", ".", ".", "6", "."],
         ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
         ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
         ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
         [".", "6", ".", ".", ".", ".", "2", "8", "."],
         [".", ".", ".", "4", "1", "9", ".", ".", "5"],
         [".", ".", ".", ".", "8", ".", ".", "7", "9"]]

print(sudokuSolver(board))
