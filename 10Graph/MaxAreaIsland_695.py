
def dfs(row, col, grid, ans, count):
    if (row, col) in ans:
        return False
    if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]) or grid[row][col] == '*':
        return False

    if grid[row][col] == 0:
        return False

    if grid[row][col] == 1:
        grid[row][col] = '*'
        ans.append((row, col))
        count[0] += 1

    dfs(row+1, col, grid, ans, count)
    dfs(row-1, col, grid, ans, count)
    dfs(row, col+1, grid, ans, count)
    dfs(row, col-1, grid, ans, count)

    return True if ans else False


def numIslands(grid):
    m = len(grid)
    n = len(grid[0])
    ans = []
    maxCount = 0
    for row in range(m):
        for col in range(n):
            count = [0]
            if dfs(row, col, grid, ans, count):
                maxCount = max(count[0], maxCount)
    return maxCount


grid = [[0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0], [
    0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0]]

# grid = [[0, 0, 0, 0, 0, 0, 0, 0]]
print(numIslands(grid))
