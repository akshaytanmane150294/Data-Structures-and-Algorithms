

def flipingmatrix(grid):
    m, n = len(grid), len(grid[0])
    for i in range(m):
        if grid[i][0] == 0:
            for j in range(n):
                grid[i][j] ^= 1
    score = m * (1 << (n - 1))
    for j in range(1, n):
        ones = sum(grid[i][j] for i in range(m))
        maxOnes = max(ones, m - ones)
        score += maxOnes * (1 << (n - 1 - j))
    return score


mat = [[0, 0, 1, 1], [1, 0, 1, 0], [1, 1, 0, 0]]
# mat = [[0]]
print(flipingmatrix(mat))
