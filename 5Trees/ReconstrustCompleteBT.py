from collections import deque


class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class CompleteBT:
    def __init__(self, data=None):
        self.root = data

    # Iterative way

    def constructBT(self, traversal):
        n = len(traversal)
        if self.root is None:
            self.root = Node(traversal[0])
        queue = deque([self.root])
        i = 1
        while queue and i < n:
            node = queue.popleft()
            if i < n:
                node.left = Node(traversal[i])
                queue.append(node.left)
                i += 1
            if i < n:
                node.right = Node(traversal[i])
                queue.append(node.right)
                i += 1
        return self.root

    # Recursive way
    def constructionRecusrive(self, traversal, idx):
        if idx >= len(traversal):
            return None
        node = Node(traversal[idx])
        node.left = self.constructionRecusrive(traversal, 2*idx+1)
        node.right = self.constructionRecusrive(traversal, 2*idx+2)
        return node

    def solve(self, traversal):
        self.constructionRecusrive(traversal, 0)


obj = CompleteBT()
obj.solve([2, 1, 3, 5, 7, 6, 4])
