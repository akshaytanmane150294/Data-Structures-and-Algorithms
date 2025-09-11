

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
    def __init__(self, root=None):
        self.root = root

    def solve(self, root, sum):
        if root is None:
            return
        self.solve(root.right, sum)
        sum[0] += root.val
        root.val = sum[0]
        self.solve(root.left, sum)

    def convertBSTTOGreaterTree(self, root):
        sum = [0]
        self.solve(root, sum)
        return root


obj = BST()
obj.root = Node(4)
obj.root.right = Node(6)
obj.root.right.right = Node(7)
obj.root.right.right.right = Node(8)
obj.root.right.left = Node(5)

obj.root.left = Node(1)
obj.root.left.left = Node(1)
obj.root.left.right = Node(2)
obj.root.left.right.right = Node(3)

print(obj.convertBSTTOGreaterTree(obj.root))
