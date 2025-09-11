def isBipartite(graph):
    n = len(graph)
    notcolor = [-1]*n

    def dfs(node, c):
        notcolor[node] = c
        for neibour in graph[node]:
            if notcolor[neibour] == -1:
                if not dfs(neibour,1-c):
                    return False
            elif notcolor[neibour] == notcolor[node]:
                return False
        return True
            
    for i in range(n):
        if notcolor[i] == -1:
            if not dfs(i, 0):
                return False
    return True
print(isBipartite( [[1,3],[0,2],[1,3],[0,2]]))