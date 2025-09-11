
"""
0 representing an empty cell,
1 representing a fresh orange, or
2 representing a rotten orange.
Every minute, any fresh orange that is 4-directionally 
adjacent to a rotten orange becomes rotten.

Return the minimum number of minutes that must elapse 
until no cell has a fresh orange. If this is impossible, return -1.
"""
from collections import deque


# def dfs(grids, row, col, time, newArray):
#     if row < 0 or col < 0 or row >= len(grids) or col >= len(grids[0]):
#         return
#     if grids[row][col] == 0 or grid[row][col] == 2:
#         return
#     if grids[row][col] == 1:
#         grids[row][col] = 2
#         newArray.append([row, col])
#     else:
#         return


# def solve(grids, row, col, time):
#     if grids[row][col] == 2:
#         directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
#         queue = deque([[row, col]])
#         while queue:
#             r, c = queue.popleft()
#             for new_r, new_c in directions:
#                 gen_r = r+new_r
#                 gen_c = c+new_c
#                 dfs(grids, gen_r, gen_c, time, queue)
#     else:
#         return

def is_valid(i, j, n, m, grids):
    if i >= 0 and j >= 0 and i < n and j < m and grids[i][j] == 1:
        return True
    return False


def OrangeRotten(grids):
    n = len(grids)
    m = len(grids[0])
    time = 0
    fresh = 0
    queue = deque([])
    for row in range(n):
        for col in range(m):
            if grids[row][col] == 2:
                queue.append([row, col])
            elif grids[row][col] == 1:
                fresh += 1

    if fresh == 0:
        return 0

    while queue:
        size = len(queue)
        temp = 0
        while size > 0:
            r, c = queue.popleft()
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for dir_r, dir_c in directions:
                new_r = r + dir_r
                new_c = c + dir_c
                if is_valid(new_r, new_c, n, m, grids):
                    temp += 1
                    grids[new_r][new_c] = 2
                    queue.append([new_r, new_c])
            size -= 1
        if temp != 0:
            time += 1

    for row in range(n):
        for col in range(m):
            if grids[row][col] == 1:
                time = 0
    return -1 if time == 0 else time


# grid = [[2, 1, 1],
#         [0, 1, 1],
#         [1, 0, 1]]

grid = [[2, 1, 1],
        [1, 1, 0],
        [0, 1, 1]]
print(OrangeRotten(grid))
