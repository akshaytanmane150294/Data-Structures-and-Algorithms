
import heapq
def diagonalSort(mat):
    n = len(mat)
    m = len(mat[0])

    # digonal col wise
    for col in range(m):
        i = 0
        j = col
        heap = []
        while i < n and j < m:
            heapq.heappush(heap, mat[i][j])
            i += 1
            j += 1
        
        i = 0
        j = col
        while i < n and j < m:
            mat[i][j] = heapq.heappop(heap)
            i += 1
            j += 1
    
    # diagonal row wise
    for row in range(1, n):
        i = row
        j = 0
        heap = []
        while i < n and j < m:
            heapq.heappush(heap, mat[i][j])
            i += 1
            j += 1
        
        i = row
        j = 0
        while i < n and j < m:
            mat[i][j] = heapq.heappop(heap)
            i += 1
            j += 1
    return mat 
            
# print(diagonalSort([[3,3,1,1],
#                     [2,2,1,2],
#                     [1,1,1,2]]))




# i - j same diagonal method
from collections import defaultdict
def diagonalsortMain_method(mat):
    n = len(mat)
    m = len(mat[0])
    
    adjlist = defaultdict(list)
    for i in range(n):
        for j in range(m):
            # i - j same diagonal method
            adjlist[i-j].append(mat[i][j])
    
    for key in adjlist:
        adjlist[key].sort(reverse=True)
    
    for i in range(n):
        for j in range(m):
            mat[i][j] = adjlist[i-j].pop()
    return mat
    
print(diagonalsortMain_method([[3,3,1,1],
                    [2,2,1,2],
                    [1,1,1,2]]))