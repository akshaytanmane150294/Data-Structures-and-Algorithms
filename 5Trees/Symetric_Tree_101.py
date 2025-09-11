class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Bst:
    def __init__(self, root=None):
        self.root = root

    def checkSymetric(self, rootl, rootr):
        if rootl is None and rootr is None:
            return True

        # Iska mtlb hai niche wala
        #    if (rootl is None and rootr is not None) or (rootl is not None and rootr is None):
        #        return False
        if rootl is None or rootr is None:
            return False

        # Diff between this code

        # If rootl.val == rootr.val, it always returns True
        # after making the recursive call, without checking
        # whether the subtrees are actually symmetric.

        # if rootl.val == rootr.val:
        #     self.checkSymetric(rootl.left, rootr.right)
        #     self.checkSymetric(rootl.right, rootr.left)
        #     return True
        # return False

        # This snippet checks three conditions in one line:
        if rootl.val == rootr.val and self.checkSymetric(rootl.left, rootr.right) and self.checkSymetric(rootl.right, rootr.left):
            return True
        return False

    def SymetricTree(self, root):
        if root is None:
            return True
        return self.checkSymetric(root.left, root.right)


obj = Bst()
obj.root = Node(1)

obj.root.left = Node(2)
obj.root.left.right = Node(4)
obj.root.left.left = Node(3)


obj.root.right = Node(2)
obj.root.right.left = Node(4)
obj.root.right.right = Node(3)
print(obj.SymetricTree(obj.root))
