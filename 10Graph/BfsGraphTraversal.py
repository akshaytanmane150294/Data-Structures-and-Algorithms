

from  collections import deque
def BFSGraphTraversal(v,edges):
    adjlist = {i:edges[i] for i in range(v)}
    queue = deque([0])
    visited = [0]*v
    visited[0] = 1
    ans = []
    while queue:
        node = queue.popleft()
        ans.append(node)
        
        for j in range(len(adjlist[node])):
            if visited[adjlist[node][j]] != 1:
                visited[adjlist[node][j]] = 1
                queue.append(adjlist[node][j])
    return ans
print(BFSGraphTraversal(5, [[2, 3, 1], [0], [0, 4], [0], [2]]))