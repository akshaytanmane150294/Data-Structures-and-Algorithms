from collections import deque
def solve(hsh, i ,n, res):
    queue = deque([(i)])
    hshset = set()
    count = 0
    while queue:
        val = queue.popleft()
        for neigh in hsh[val]:
             
            
def sumOfDistanceonTree(n, edges):
    
    hsh = {i:[] for i in range(n)}
    for u,v in edges:
        hsh[u].append(v)
        hsh[v].append(u)
    res = []
    return solve(hsh, 0, n, res)
print(sumOfDistanceonTree(6, [[0,1],[0,2],[2,3],[2,4],[2,5]]))
    
    