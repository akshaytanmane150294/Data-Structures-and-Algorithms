def solve(n, row, col, grid, ans, path):
    if row < 0 or col < 0 or row >= n or col >= n or grid[row][col] == 0 or grid[row][col] == -1:
        return False

    if row == n-1 and col == n-1:
        ans.append(path)
        return True

    grid[row][col] = -1

    solve(n, row, col+1, grid, ans, path+"R")
    solve(n, row+1, col, grid, ans, path+"D")
    solve(n, row, col-1, grid, ans, path+"L")
    solve(n, row-1, col, grid, ans, path+"U")

    grid[row][col] = 1
    return ans


def ratInMaze(grid):
    n = len(grid)
    ans = []
    path = ""
    return solve(n, 0, 0, grid, ans, path)


grid = [[1, 0, 0, 0],
        [1, 1, 0, 1],
        [1, 1, 0, 0],
        [0, 1, 1, 1]]
print(ratInMaze(grid))
