from collections import defaultdict


class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
    def __init__(self, root=None):
        self.root = root

    def solve(self, root, map, result):
        if root is None:
            return "None"
        s = str(root.val) + "," + self.solve(root.left, map, result) + \
            "," + self.solve(root.right, map, result)

        if map[s] == 1:
            result.append(root)
        map[s] += 1
        return s

    def FindDuplicatesubtree(self, root):
        map = defaultdict(int)
        result = []
        self.solve(root, map, result)
        return result


obj = BST()
obj.root = Node(1)
obj.root.left = Node(2)
obj.root.left.left = Node(4)
obj.root.right = Node(3)
obj.root.right.left = Node(2)
obj.root.right.left.left = Node(4)
obj.root.right.right = Node(4)
obj.FindDuplicatesubtree(obj.root)
