
def redundantConnection(edges):
    n = len(edges)
    parent = [i for i in range(len(edges))]
    rank = [1]*n

    def find(n1):
        res = n1
        while res != parent[res]:
            parent[res] = parent[parent[res]]
            res = parent[res]
        return res

    def union(n1, n2):
        p1, p2 = find(n1), find(n2)
        if p1 == p2:
            return False
        if rank[p2] > rank[p1]:
            parent[p2] = p1
            rank[p2] += rank[p1]
        else:
            parent[p1] = p2
            rank[p1] += rank[p2]
        return True

    for n1, n2 in edges:
        if not union(n1, n2):
            return [n1, n2]


edges = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
print(redundantConnection(edges))
