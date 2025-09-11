

def numberOfProvinces(matrix):
    n = len(matrix)
    visited = {i: False for i in range(n)}
    count = 0

    def dfs(i, n, matrix, visited):
        visited[i] = True
        adj = []
        for j in range(n):
            if matrix[i][j] == 1:
                adj.append(j)
        for x in adj:
            if not visited[x]:
                dfs(x, n, matrix, visited)

    for i in range(n):
        if not visited[i]:
            count += 1
            dfs(i, n, matrix, visited)
    return count


# print(numberOfProvinces([[1, 1, 0],
#                          [1, 1, 0],
#                          [0, 0, 1]]))
print(numberOfProvinces([[1, 0, 0],
                         [0, 1, 0],
                         [0, 0, 1]]))
