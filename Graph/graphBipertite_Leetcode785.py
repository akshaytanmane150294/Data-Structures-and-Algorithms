
def isBipartite(graph):
    odd = [0]* len(graph)
    
    def bfs(i):
        if odd[i]:
            return True
        queue = [i]
        odd[i] = -1
        while queue:
            i = queue.pop(0)
            for nei in graph[i]:
                if odd[i] == odd[nei]:
                    return False
                elif not odd[nei]:
                    queue.append(nei)
                    odd[nei] = -1 * odd[i]
        return True
           
    for i in range(len(graph)):
        if not bfs(i):
            return False
    return True            


# print(isBipartite([[1,2,3],[0,2],[0,1,3],[0,2]]))
print(isBipartite([[1,3],[0,2],[1,3],[0,2]]))