class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BT:
    def __init__(self, root=None):
        self.root = root

    def TrimBST(self, root, low, high):
        if root is None:
            return None
        if root.val > high:
            return self.TrimBST(root.left, low, high)
        if root.val < low:
            return self.TrimBST(root.right, low, high)

        root.left = self.TrimBST(root.left, low, high)
        root.right = self.TrimBST(root.right, low, high)

        return root
