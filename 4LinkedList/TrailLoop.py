class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve1(h):
    visited = set()
    curr = h
    while curr:
        if curr in visited:
            return curr == h
        visited.add(curr)
        curr = curr.next
    return False


def solve(n, edges):
    adj = {i: Node(i) for i in range(1, n+1)}
    for u, v in edges:
        adj[u].next = adj[v]
    return adj[1]


for _ in range(int(input())):
    n, k = map(int, input().split())
    edges = [tuple(map(int, input().strip().split())) for _ in range(k)]
    h = solve(n, edges)
    print("Yes") if solve1(h) else print("NO")
