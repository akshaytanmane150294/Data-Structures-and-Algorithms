

def surroundedRegion(board):
    rows = len(board)
    cols = len(board[0])
    visited = set()

    def dfsBorder(r, c, board, visited):
        if r < 0 or c < 0 or r >= len(board) or c >= len(board[0]) or (r, c) in visited:
            return
        if board[r][c] == 'O':
            board[r][c] = 'B'
            visited.add((r, c))
            dfsBorder(r+1, c, board, visited)
            dfsBorder(r-1, c, board, visited)
            dfsBorder(r, c+1, board, visited)
            dfsBorder(r, c-1, board, visited)

    for r in range(rows):
        dfsBorder(r, 0, board,  visited)
        dfsBorder(r, cols-1, board,  visited)

    for c in range(cols):
        dfsBorder(0, c, board,  visited)
        dfsBorder(rows-1, c, board, visited)

    def dfsMain(r, c, board, visited2):
        if r <= 0 or c <= 0 or r >= len(board)-1 or c >= len(board[0])-1 or (r, c) in visited2:
            return
        visited2.add((r, c))
        if board[r][c] == 'O':
            board[r][c] = 'X'
        dfsMain(r+1, c, board, visited2)
        dfsMain(r-1, c, board, visited2)
        dfsMain(r, c+1, board, visited2)
        dfsMain(r, c-1, board, visited2)

    visited2 = set()
    for r in range(rows):
        for c in range(cols):
            if board[r][c] != 'X':
                dfsMain(r, c, board, visited2)

    for r, c in visited:
        if board[r][c] == 'B':
            board[r][c] = 'O'
    return board


board = [["X", "X", "X", "X"],
         ["X", "O", "O", "X"],
         ["X", "X", "O", "X"],
         ["X", "O", "X", "X"]]
print(surroundedRegion(board))
