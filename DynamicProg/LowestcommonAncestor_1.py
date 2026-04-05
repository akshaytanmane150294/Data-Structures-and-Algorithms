# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def solve(self, root, p, q):
        # Base condition:
        if root is None:
            return 0

        # if any side is Match
        if root == q or root == p:
            return root

        # Hypothesis
        left = self.solve(root.left, p, q)
        right = self.solve(root.right, p, q)

        # If both sides non-null -> this is LCA
        if left and right:
            return root

        return left if left else right

    def lowestCommonAncestor(self, root, p, q):
        return self.solve(root, p, q)