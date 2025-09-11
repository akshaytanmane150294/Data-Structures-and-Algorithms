
def dfs(i, visited, currvisted, adj, result):
    visited[i] = True
    currvisted[i] = True

    for neighbor in adj[i]:
        if not visited[neighbor]:
            if dfs(neighbor, visited, currvisted, adj, result):
                return True
        elif visited[neighbor] and currvisted[neighbor]:
            return True

    currvisted[i] = False
    result.append(i)


def courseScheduling(numCourses, prerequisite):
    n = numCourses
    visited = n*[False]
    currvisted = n*[False]
    adj = {i: [] for i in range(n)}
    if prerequisite:
        for u, v in prerequisite:
            adj[u].append(v)
    result = []
    for i in range(n):
        if not visited[i]:
            if dfs(i, visited, currvisted, adj, result):
                return []
    return result


numCourses = 2
prerequisite = []
print(courseScheduling(numCourses, prerequisite))
