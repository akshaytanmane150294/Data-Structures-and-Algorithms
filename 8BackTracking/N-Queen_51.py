
def Isvalid(board, row, col, n):
    # Horizontal
    for i in range(n):
        if board[row][i] == 'Q':
            return False

    # Vertical
    for k in range(n):
        if board[k][col] == 'Q':
            return False

    # Right Diagonal

    # for i, j in zip(range(row, -1, -1), range(col, n, 1)):
    # if board[i][j] == 'Q':
    # return False

    i = row - 1
    j = col + 1
    while i >= 0 and j < n:
        if board[i][j] == 'Q':
            return False
        i -= 1
        j += 1

    # Left Diagonal

    # for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
    # if board[i][j] == 'Q':
    # return False

    i = row - 1
    j = col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 'Q':
            return False
        i -= 1
        j -= 1
    return True


def nQueens(board, row, n, result):
    if row == n:
        solution = [''.join(r) for r in board]
        result.append(solution)
        return

    for col in range(n):
        if Isvalid(board, row, col, n):
            board[row][col] = 'Q'
            nQueens(board, row+1, n, result)
            board[row][col] = '.'


def solveNQueens(n):
    board = [['.' for _ in range(n)] for _ in range(n)]
    result = []
    nQueens(board, 0, n, result)
    return result


n = 4
print(solveNQueens(n))
