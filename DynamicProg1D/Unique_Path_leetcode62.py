def uniquePaths(m, n):
    def solve(i, j, m, n):
        if (i == m-1 and j == n-1):
            return 1
        if (i < 0 or i >= m or j < 0 or j >= n):
            return 0
        right = solve(i, j+1, m, n)
        down = solve(i+1, j, m, n)
        return (right + down)
    return solve(0, 0, m, n)


print(uniquePaths(3, 7))
