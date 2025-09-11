def numOfIsland(grid):
    if not grid:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    visited = set()
    islands = 0
    
    def bfs(r, c):
        queue = []
        visited.add((r,c))
        queue.append((r,c))
        while queue:
            row, col = queue.pop(-1)
            directions = [[1,0],[-1,0],[0,1],[0,-1]]
            for dr, dc in directions:
                r, c = dr+ row , dc+col
                if (r in range(rows) and c in range(cols) and grid[r][c] == '1' and (r,c) not in visited):
                    visited.add((r,c))
                    queue.append((r,c))
                    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and (r,c) not in visited:
                bfs(r,c)
                islands += 1
    return islands

print(numOfIsland([
  ["1","1","0","0","1"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]))