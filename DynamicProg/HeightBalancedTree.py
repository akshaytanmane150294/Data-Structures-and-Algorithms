# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def solve(self, root, res):

        # Base Condition
        if root is None:
            return 0

        # Hypothesis
        leftside = self.solve(root.left, res)
        rightside = self.solve(root.right, res)

        # Induction
        temp = 1 + max(leftside, rightside) 
        if abs(leftside - rightside) > 1:
            res[0] = False
            return -1
        return temp

    def maxPathSum(self, root) -> int:
        res = [float('-inf')]
        self.solve(root, res)
        return res[0]

