
def dfs(i, visited, currvisted, adj):
    visited[i] = True
    currvisted[i] = True

    for neighbor in adj[i]:
        if not visited[neighbor]:
            if dfs(neighbor, visited, currvisted, adj):
                return True
        elif visited[neighbor] and currvisted[neighbor]:
            return True

    currvisted[i] = False
    return False


def courseScheduling(numCourses, prerequisite):
    n = numCourses
    visited = n*[False]
    currvisted = n*[False]
    adj = {i: [] for i in range(n)}
    for u, v in prerequisite:
        adj[u].append(v)

    for i in range(n):
        if not visited[i]:
            if dfs(i, visited, currvisted, adj):
                return False
    return True


numCourses = 4
prerequisite = [[0, 1], [1, 2], [2, 3], [3, 1]]
print(courseScheduling(numCourses, prerequisite))
