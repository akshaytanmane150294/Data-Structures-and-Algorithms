def dfs(r, c, idx, word, board):

    # yha per word ka len ko track rkh rhe h
    if idx == len(word):
        return True

    if r < 0 or c < 0 or r >= len(board) or c >= len(board[0]) or board[r][c] != word[idx]:
        return False

    temp = board[r][c]  # usko temp dal rhe jo mil gya
    board[r][c] = '*'  # Mark kr diye

    found = (dfs(r+1, c, idx+1, word, board) or dfs(r-1, c, idx+1, word, board) or
             dfs(r, c+1, idx+1, word, board) or dfs(r, c-1, idx+1, word, board))

    board[r][c] = temp  # wapas place kr diye
    return found


def exist(board, word):
    n = len(board)
    m = len(board[0])
    i = 0
    while i < n:
        j = 0
        while j < m:
            if board[i][j] == word[0] and dfs(i, j, 0, word, board):
                return True
            j += 1
        i += 1
    return False


board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
word = "ABCCED"
print(exist(board, word))
