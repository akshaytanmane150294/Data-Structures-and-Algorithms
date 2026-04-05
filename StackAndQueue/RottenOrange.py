from collections import deque
    
def orangesRotting(grid):
    n = len(grid)
    m = len(grid[0])
    queue = deque()
    
    fresh = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 2:
                queue.append((i,j))
            elif grid[i][j] == 1:    
                fresh += 1
                
    if fresh == 0:
        return 0
    
    direction = [(0, 1),(1, 0),(0, -1),(-1,0)]
    counter = 0
    while queue:
        for _ in range(len(queue)):
            i, j = queue.popleft()
            for dr, dc in direction:
                row ,col = dr+i,dc+j 
                if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]) or grid[row][col] != 1 or grid[row][col] == 0:
                    continue
                grid[row][col] = 2
                queue.append((row,col))
                fresh -= 1
        if queue:
            counter += 1
    return counter if fresh == 0 else -1

print(orangesRotting([[2,1,1],[1,1,0],[0,1,1]]))