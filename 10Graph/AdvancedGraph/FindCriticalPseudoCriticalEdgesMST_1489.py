class Union:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [1]*n

    def find(self, n1):
        res = n1
        while res != self.parent[res]:
            self.parent[res] = self.parent[self.parent[res]]
            res = self.parent[res]
        return res

    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)
        if p1 == p2:
            return False
        if self.rank[p1] > self.rank[p2]:
            self.parent[p2] = p1
            self.rank[p1] += self.rank[p2]
        else:
            self.parent[p1] = p2
            self.rank[p2] += self.rank[p1]
        return True


def findCriticalAndPseudoCriticalEdges(n, edges):
    for i, e in enumerate(edges):
        e.append(i)

    edges.sort(key=lambda e: e[2])
    mst_weight = 0
    uf = Union(n)
    for v1, v2, wei, i in edges:
        if uf.union(v1, v2):
            mst_weight += wei

    critical, pseudo = [], []
    for n1, n2, e_weight, i in edges:
        # Try without curr edge
        weight = 0
        uf = Union(n)
        for v1, v2, w, j in edges:
            if i != j and uf.union(v1, v2):
                weight += w
        if max(uf.rank) != n or weight > mst_weight:
            critical.append(i)
            continue

        # Try with curr edge
        uf = Union(n)
        uf.union(n1, n2)
        weight = e_weight
        for v1, v2, w, j in edges:
            if uf.union(v1, v2):
                weight += w
        if weight == mst_weight:
            pseudo.append(i)
    return [critical, pseudo]


n = 5
edges = [[0, 1, 1], [1, 2, 1], [2, 3, 2], [
    0, 3, 2], [0, 4, 3], [3, 4, 3], [1, 4, 6]]
print(findCriticalAndPseudoCriticalEdges(n, edges))
