
def dfs(row, col, grid, ans):

    if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]) or grid[row][col] == '*':
        return False

    if grid[row][col] == '0':
        return False

    if grid[row][col] == '1':
        grid[row][col] = '*'
        ans.append(grid[row][col])
        count += 1

    dfs(row+1, col, grid, ans)
    dfs(row-1, col, grid, ans)
    dfs(row, col+1, grid, ans)
    dfs(row, col-1, grid, ans)

    return True if ans else False


def numIslands(grid):
    m = len(grid)
    n = len(grid[0])
    count = 0
    ans = []
    for row in range(m):
        for col in range(n):
            if dfs(row, col, grid, ans):
                count += 1
    return count


grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"]
]
print(numIslands(grid))
