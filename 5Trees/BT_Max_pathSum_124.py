class TreeNode:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BT:
    def __init__(self, root=None):
        self.root = root
        self.maxSum = float('-inf')

    def solve(self, root):
        if root is None:
            return 0

        leftsub = self.solve(root.left)
        rightsub = self.solve(root.right)

        nichedonoleft_and_right = leftsub+rightsub+root.val
        koi_ek_left_or_right = max(leftsub, rightsub)+root.val
        only_root = root.val
        self.maxSum = max(self.maxSum, nichedonoleft_and_right,
                          koi_ek_left_or_right, only_root)
        return max(koi_ek_left_or_right, only_root)

    def BTmaxPathsum(self, root):
        self.solve(root)
        return self.maxSum
