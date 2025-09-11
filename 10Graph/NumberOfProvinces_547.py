

def numberOfProvinces(isConnected):
    n = len(isConnected)
    parent = [i for i in range(n)]
    rank = [1]*n

    def find(n1):
        res = n1
        while res != parent[res]:
            parent[res] = parent[parent[res]]
            res = parent[res]
        return res

    def Union(n1, n2):
        p1, p2 = find(n1), find(n2)

        if p1 == p2:
            return 0

        if rank[p2] > rank[p1]:
            parent[p1] = p2
            rank[p2] += rank[p1]
        else:
            parent[p2] = p1
            rank[p1] += rank[p2]
        return 1

    res = n
    for i in range(n):
        for j in range(n):
            if isConnected[i][j] == 1:
                res -= Union(i, j)
    return res


isConnected = [[1, 1, 0],
               [1, 1, 0],
               [0, 0, 1]]
print(numberOfProvinces(isConnected))
