
class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
    def __init__(self, root=None):
        self.root = root

    def intersionHelp(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            return self.insertion(self.root, data)

    def insertion(self, root, data):
        if data < root.val:
            if root.left:
                self.insertion(root.left, data)
            else:
                root.left = Node(data)
        else:
            if root.right:
                self.insertion(root.right, data)
            else:
                root.right = Node(data)
        return root

    def solve(self, root, result):
        if root is None:
            return 0
        left = self.solve(root.left, result)
        right = self.solve(root.right, result)
        result[0] = max(result[0], left+right)
        return max(left, right) + 1

    def diaMeterBinaryTree(self, root):
        if root is None:
            return 0
        result = [0]
        self.solve(root, result)
        return result[0]

    def printInorder(self, root):
        if root:
            self.printInorder(root.left)
            print(root.val, end="->")
            self.printInorder(root.right)


obj = BST()
# for i in [1, 2, 3, 4, 5]:
#     obj.intersionHelp(i)
# count = 0

obj.root = Node(1)
obj.root.left = Node(2)
obj.root.right = Node(3)
obj.root.left.left = Node(4)
obj.root.left.right = Node(5)
print(obj.diaMeterBinaryTree(obj.root))
