
from collections import deque


class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
    def __init__(self, root=None):
        self.root = root

    def solve(self, start, end):
        if start > end:
            return [None]
        if start == end:
            root = Node(start)
            return [root]
        result = []
        for i in range(start, end+1):
            leftBST = self.solve(start, i-1)
            rightBST = self.solve(i+1, end)
            for leftRoot in leftBST:
                for rightRoot in rightBST:
                    root = Node(i)
                    root.left = leftRoot
                    root.right = rightRoot
                    result.append(root)
        return result

    def UniqueBST(self, n):
        queue = deque()
        return self.solve(1, n)


obj = BST()
print(obj.UniqueBST(3))
