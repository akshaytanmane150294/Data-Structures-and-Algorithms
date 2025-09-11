
class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BinaryTree:
    def __init__(self, root=None) -> None:
        self.root = root

    def insertionBSTroot(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self.insertionBST(self.root, data)

    def insertionBST(self, root, data):
        if data < root.val:
            if root.left:
                self.insertionBST(root.left, data)
            else:
                root.left = Node(data)
        else:
            if root.right:
                self.insertionBST(root.right, data)
            else:
                root.right = Node(data)
        return self.root

    def printInOrder(self, root):
        if root:
            self.printInOrder(root.left)
            print(root.val, end="->")
            self.printInOrder(root.right)


obj = BinaryTree()
for i in [10, 5, 20, 3, 7, 15]:
    obj.insertionBSTroot(i)
obj.printInOrder(obj.root)
