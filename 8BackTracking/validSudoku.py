class Solution:
    def isValid(self, board, row, col, dig):
        #  Vertically
        for j in range(len(board)):
            if board[row][j] == dig:
                return False

        # Horizontally
        for k in range(len(board)):
            if board[k][col] == dig:
                return False

        # Grid
        srow = (row//3)*3
        scol = (col//3)*3
        for i in range(srow, srow+3):
            for j in range(scol, scol+3):
                if board[i][j] == dig:
                    return False

        return True

    def solve(self, board):
        for i in range(9):
            for j in range(9):
                if board[i][j] != '.':
                    num = board[i][j]
                    board[i][j] = '.'
                    if not self.isValid(board, i, j, num):
                        return False
                    
                    # backtracking
                    board[i][j] = '.'
        return True

    def isValidSudoku(self, board) -> bool:
        return self.solve(board)