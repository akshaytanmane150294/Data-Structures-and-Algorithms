

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BT:
    def __init__(self, root=None):
        self.root = root

    def flipEquivalent(self, root1, root2):

        if root1 is None and root2 is None:
            return True
        if root1 is None or root2 is None:
            return False
        if root1.val == root2.val:
            withoutflip = self.flipEquivalent(
                root1.left, root2.left) and self.flipEquivalent(root1.right, root2.right)
            withflip = self.flipEquivalent(
                root1.left, root2.right) and self.flipEquivalent(root1.right, root2.left)
            return withflip or withoutflip
        return False


obj = BT()
obj.root = Node()
obj.root = Node()
obj.root = Node()
obj.root = Node()
obj.root = Node()
obj.root = Node()
obj.root = Node()
