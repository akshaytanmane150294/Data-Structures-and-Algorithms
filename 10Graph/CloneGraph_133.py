
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def cloneGraph(node: 'Node'):
    oldtoNew = {}

    def dfs(node):
        if node in oldtoNew:
            return oldtoNew[node]

        copy = Node(node.val)
        oldtoNew[node] = copy
        for neibour in node.neighbors:
            copy.neighbors.append(dfs(neibour))
        return copy
    return dfs(node) if node else None


n1 = Node(1)
n2 = Node(2)
n3 = Node(3)
n4 = Node(4)

n1.neighbors = [n2, n4]
n2.neighbors = [n1, n3]
n3.neighbors = [n2, n4]
n4.neighbors = [n1, n3]

# Cloning the graph
cloneGraph(n1)
