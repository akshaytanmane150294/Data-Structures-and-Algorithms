def shortestPathMatrix(grid):
    n = len(grid)
    q = [(0, 0, 1)] # r, c, length
    visited = set((0, 0))
    direct = [[0, 1], [1, 0], [0, -1], [-1, 0],
              [1, 1], [-1, -1], [1, -1], [-1, 1]]
    
    while q:
            r, c, length = q.pop(0)
            if (min(r, c) < 0 or max(r, c) >= n or
                grid[r][c]):
                continue
            
            if r == n - 1 and c == n - 1:
                return length
            
            for dr, dc in direct:
                if (r + dr, c + dc) not in visited:
                    q.append((r + dr, c + dc, length + 1))
                    visited.add((r + dr, c + dc))
    return -1

print(shortestPathMatrix(
    # [[1, 0, 0], [1, 1, 0], [1, 1, 0]]
    # [[0,0,0],[1,1,0],[1,1,0]]
    [[0,0,0,0],[1,0,0,1],[0,1,0,0],[0,0,0,0]]
    # [[0,0,0], [1,1,0], [1,1,0]]
))
