import math
from collections import deque
import sys


def is_blocked(x, y, circles, R):
    for cx, cy in circles:
        if (x - cx)**2 + (y - cy)**2 <= R*R:
            return True
    return False


def bfs(Nx, Ny, circles, R):
    if is_blocked(0, 0, circles, R):
        return False
    visited = [[False] * (Ny + 1) for _ in range(Nx + 1)]
    queue = deque()
    queue.append((0, 0))
    visited[0][0] = True

    while queue:
        x, y = queue.popleft()
        if x == Nx and y == Ny:
            return True
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                if 0 <= nx <= Nx and 0 <= ny <= Ny and not visited[nx][ny]:
                    if not is_blocked(nx, ny, circles, R):
                        visited[nx][ny] = True
                        queue.append((nx, ny))
    return False


Nx = 2
Ny = 3
numCircle = 2
rad = 2
cirx_cordinate = [0, 1]
ciry_cordinate = [3, 2]

# 2nd Approach


def is_valid_path(Nx, Ny, M, X, Y, R):
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),          (0, 1),
        (1, -1),  (1, 0), (1, 1)
    ]

    visited = [[False] * (Ny + 1) for _ in range(Nx + 1)]
    unsafe = [[False] * (Ny + 1) for _ in range(Nx + 1)]

    for i in range(Nx + 1):
        for j in range(Ny + 1):
            for k in range(M):
                if math.hypot(i - X[k], j - Y[k]) <= R:
                    unsafe[i][j] = True
                    break

    if unsafe[0][0] or unsafe[Nx][Ny]:
        return 0

    queue = deque()
    queue.append((0, 0))
    visited[0][0] = True

    while queue:
        x, y = queue.popleft()
        if x == Nx and y == Ny:
            return 1

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx <= Nx and 0 <= ny <= Ny:
                if not visited[nx][ny] and not unsafe[nx][ny]:
                    visited[nx][ny] = True
                    queue.append((nx, ny))

    return 0


# Read input
T = int(input())
for _ in range(T):
    Nx, Ny = map(int, input().split())
    M, R = map(int, input().split())
    X = list(map(int, input().split()))
    Y = list(map(int, input().split()))
    print(is_valid_path(Nx, Ny, M, X, Y, R))
