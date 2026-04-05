


from collections import deque
def parallelCourse(n, edges, time):
    indegree = [0]*n
    
    adj = {i:[] for i in range(n)}
    for u, v in edges:
        adj[v-1].append(u-1)
        
    for i in range(n):
        for j in range(len(adj[i])):
            indegree[adj[i][j]] += 1
    
    queue = deque()
    for i in range(n):
        if indegree[i] == 0:
            queue.append(i)
    
    coursetime = [0]*n
    while queue:
        node = queue.popleft()
        
        for j in range(len(adj[node])):
            indegree[adj[node][j]] -= 1
            if indegree[adj[node][j]] == 0:
                queue.append(adj[node][j])
            
            coursetime[adj[node][j]] = max(coursetime[adj[node][j]], coursetime[node]+ time[node])
    
    ans = 0
    for i in range(n):
        ans = max(ans, coursetime[i]+time[i])
    return ans

print(parallelCourse(5, [[1,5],[2,5],[3,5],[3,4],[4,5]], [1,2,3,4,5]))