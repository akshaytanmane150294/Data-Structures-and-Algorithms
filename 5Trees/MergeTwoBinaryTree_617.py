class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Bst:
    def __init__(self, root=None):
        self.root = root

    def mergeTwoBinaryTree(self, root, root1):
        if root is None and root1 is None:
            return None
        if root is None:
            return root1
        if root1 is None:
            return root
        newNode = Node(root.val + root1.val)
        newNode.left = self.mergeTwoBinaryTree(root.left, root1.left)
        newNode.right = self.mergeTwoBinaryTree(root.right, root1.right)
        return newNode


obj = Bst()
obj.root = Node(1)
obj.root.left = Node(3)
obj.root.left.left = Node(5)
obj.root.right = Node(2)

obj1 = Bst()
obj1.root = Node(2)
obj1.root.left = Node(1)
obj1.root.right = Node(3)
obj1.root.left.right = Node(4)
obj1.root.right.right = Node(7)

obj.mergeTwoBinaryTree(obj.root, obj1.root)
