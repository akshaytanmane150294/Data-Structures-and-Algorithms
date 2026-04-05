

def maxSkilineBuilding(grid):
            n = len(grid)
            m = len(grid[0])
            rowMax = [0]*n
            colMax = [0]*m
            
            # row wise max
            for i in range(n):
                rowMax[i] = max(grid[i])    
                
            # col wise max
            for j in range(m):
                maxValue = 0
                for i in range(n):
                    maxValue = max(maxValue, grid[i][j])
                colMax[j] = maxValue
            
            maxtotal = 0
            for i in range(n):
                for j in range(m):
                    val = min(rowMax[i], colMax[j])
                    maxtotal += val - grid[i][j]
            return maxtotal
        
print(maxSkilineBuilding([[59,88,44],
                         [3,18,38],
                         [21,26,51]]))

                        
                        
                        #  [[8, 4, 8, 7],
                        #   [7, 4, 7, 7],
                        #   [9, 4, 8, 7],
                        #   [3, 3, 3, 3]]
                         
                         
                        
                         