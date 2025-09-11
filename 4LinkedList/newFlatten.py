class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.child = None


def solve(edges, n):
    adj = {i: Node(i) for i in range(1, n+1)}

    for u, v, child in edges:
        if child == 1:
            adj[u].child = adj[v]
        else:
            adj[u].next = adj[v]
    print(adj)


def flatten(head):
    if head is None:
        return None


for _ in range(int(input())):
    n = int(input())
    edges = [tuple(map(int, input().strip().split())) for _ in range(n-1)]
    ans = solve(edges, n)
