

def mostStonedRemoved(stones):
    n = len(stones)
    visited = {i: False for i in range(n)}

    def dfs(index, stones, visited):
        visited[index] = True
        for i in range(n):
            row = stones[index][0]
            col = stones[index][1]
            if ((visited[i] == False) and (stones[i][0] == row or stones[i][1] == col)):
                dfs(i, stones, visited)
    count = 0
    for i in range(n):
        if not visited[i]:
            dfs(i, stones, visited)
            count += 1
    return (n - count)


stones = [[0, 0], [0, 1], [1, 0], [1, 2], [2, 1], [2, 2]]
print(mostStonedRemoved(stones))
