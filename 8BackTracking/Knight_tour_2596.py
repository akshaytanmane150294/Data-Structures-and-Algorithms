
def isValid_dfsKnight(n, row, col, grid, expectedValue):
    if row >= n or col >= n or row < 0 or col < 0:
        return False
    if grid[row][col] != expectedValue:
        return False
    if expectedValue == n*n-1:
        return True
    print(grid[row][col])
    return (isValid_dfsKnight(n, row-2, col+1, grid, expectedValue+1) or
            isValid_dfsKnight(n, row-1, col+2, grid, expectedValue+1) or
            isValid_dfsKnight(n, row+1, col+2, grid, expectedValue+1) or
            isValid_dfsKnight(n, row+2, col+1, grid, expectedValue+1) or
            isValid_dfsKnight(n, row+2, col-1, grid, expectedValue+1) or
            isValid_dfsKnight(n, row+1, col-2, grid, expectedValue+1) or
            isValid_dfsKnight(n, row-1, col-2, grid, expectedValue+1) or
            isValid_dfsKnight(n, row-2, col-1, grid, expectedValue+1))


def checkValidGrid(grid):
    n = len(grid)
    expectedValue = 0
    return isValid_dfsKnight(n, 0, 0, grid, expectedValue)


grid = [[0, 11, 16, 5, 20], [17, 4, 19, 10, 15], [
    12, 1, 8, 21, 6], [3, 18, 23, 14, 9], [24, 13, 2, 7, 22]]
print(checkValidGrid(grid))
