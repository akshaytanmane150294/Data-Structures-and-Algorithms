



def isPossible(N, p, edges):
    indegree = [0]*N
    adjlist = {i:[] for i in range(N)}
    for u, v in edges:
        adjlist[v].append(u)
        
    for i in range(N):
        for j in range(len(adjlist[i])):
            indegree[adjlist[i][j]] += 1
    
print(isPossible(4, 3, [[1,0],[2,1],[3,2]]))