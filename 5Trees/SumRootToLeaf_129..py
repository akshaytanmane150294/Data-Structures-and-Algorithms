

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BT:
    def __init__(self, root=None):
        self.root = root

    def solve(self, root, curr):
        if root is None:
            return 0

        curr = (curr*10) + root.val
        if root.left is None and root.right is None:
            return curr

        leftsub = self.solve(root.left, curr)
        rightsub = self.solve(root.right, curr)
        return leftsub+rightsub

    def RootToleft(self, root):
        self.solve(root, 0)
