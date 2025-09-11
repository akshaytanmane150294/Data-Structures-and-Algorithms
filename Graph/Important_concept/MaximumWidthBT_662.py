
from collections import deque


class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
    def __init__(self, root=None):
        self.root = root

    def MaximumWidthBT(self, root):

        # queue = deque((root, 0)) # yha pe length of que = 2

        queue = deque()  # yha pe queue ka length = 1
        queue.append((root, 0))
        maxWidth = 0
        while queue:
            n = len(queue)
            L = queue[0][1]
            R = queue[-1][1]
            maxWidth = max(maxWidth, R-L+1)
            while n:
                node, idx = queue.popleft()
                if node.left:
                    queue.append((node.left, 2*idx+1))
                if node.right:
                    queue.append((node.right, 2*idx+2))
                n -= 1
        return maxWidth


obj = BST()
obj.root = Node(1)
obj.root.left = Node(3)
obj.root.right = Node(2)
obj.root.left.left = Node(5)
obj.root.left.right = Node(3)
obj.root.right.left = Node(None)
obj.root.right.right = Node(9)
print(obj.MaximumWidthBT(obj.root))
