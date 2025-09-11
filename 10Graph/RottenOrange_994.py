
from collections import deque


def rottenOrange(grid):
    m = len(grid)
    n = len(grid[0])
    visited = []
    queue = []
    fresh = 0

    # def dfs(row, col, grid, visited, fresh):
    #     if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]) or (row, col) in visited or grid[row][col] == 0:
    #         return
    #     visited.append((row, col))
    #     queue.append([row, col])
    #     fresh[0] -= 1

    for r in range(m):
        for c in range(n):
            if grid[r][c] == 1:
                fresh += 1
            if grid[r][c] == 2:
                queue.append([r, c])
                visited.append((r, c))

    directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]
    count = 0
    while queue and fresh > 0:
        for i in range(len(queue)):
            r, c = queue.pop(0)
            for dr, dc in directions:
                row, col = dr+r, dc+c
                if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]) or grid[row][col] == 0 or (row, col) in visited:
                    continue
                visited.append((row, col))
                queue.append([row, col])
                fresh -= 1
                grid[row][col] = 2
        count += 1
    return count if fresh == 0 else -1


grid = [[2, 1, 1],
        [1, 1, 0],
        [0, 1, 1]]
print(rottenOrange(grid))

[[2, 1, 1],
 [0, 1, 1],
 [1, 0, 1]]
