

def pacific_Atlantic(height):
    rows, cols = len(height), len(height[0])
    pac, atl = set(), set()

    def dfs(r, c, visit, preheight):
        if ((r, c) in visit or r < 0 or c < 0 or r == rows
                or c == cols or height[r][c] < preheight):
            return
        visit.add((r, c))
        dfs(r+1, c, visit, height[r][c])
        dfs(r-1, c, visit, height[r][c])
        dfs(r, c+1, visit, height[r][c])
        dfs(r, c-1, visit, height[r][c])
    
    for c in range(cols):
        dfs(0, c, pac, height[0][c])
        dfs(rows-1, c, atl, height[rows-1][c])
        
    for r in range(rows):
        dfs(r,0, pac, height[r][0])
        dfs(r,cols-1, atl, height[r][cols-1])
    
    res = []
    for r in range(rows):
        for c in range(cols):
            if (r,c) in pac and (r,c) in atl:
                res.append([r,c])
    return res

print(pacific_Atlantic([[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]))
                
        
    
     
        
