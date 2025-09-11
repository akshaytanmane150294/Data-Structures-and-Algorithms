

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
    def __init__(self, root=None):
        self.root = root

    def validateBST(self, root):
        def validBST(root, left, right):
            if root is None:
                return True
            if not (root.val > left and root.val < right):
                return False
            return (validBST(root.left, left, root.val) and validBST(root.right, root.val, right))
        return validBST(root, float('-inf'), float('inf'))


obj = BST()
obj.root = Node(2)
obj.root.right = Node(3)
obj.root.left = Node(1)
print(obj.validateBST(obj.root))
# obj.root = Node()
# obj.root = Node()
# obj.root = Node()
