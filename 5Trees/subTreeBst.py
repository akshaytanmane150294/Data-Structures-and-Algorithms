

class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
    def insertionHelp(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self.insertion(self.root, data)

    def insertion(self, root, data):
        if data is None:
            return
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

    # 1 Approach Way
    def is_sameTree(self, root, root1):
        if root is None and root1 is None:
            return True
        if root is None or root1 is None:
            return False
        if root.val != root1.val:
            return False
        return self.is_sameTree(root.left, root1.left) and self.is_sameTree(root.right, root1.right)

    def subTreeAnotherTree(self, root, root1):
        if root is None:
            return False
        if root1 is None:
            return True  # Empty Tree is always a subTree

        if self.is_sameTree(root, root1):
            return True
        return (self.subTreeAnotherTree(root.left, root1) or self.subTreeAnotherTree(root.right, root1))

    # 2nd Approach Way
    def subTreeSerialization(root, root1):
        def serialization(node):
            if node is None:
                return 'X,'
            return '#' + str(node.val) + ',' + serialization(node.left) + serialization(node.right)
        s1 = serialization(root)
        s2 = serialization(root1)
        return 1 if s2 in s1 else 0
