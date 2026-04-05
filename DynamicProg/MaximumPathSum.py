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

        #Induction
        temp = max(max(leftside, rightside) + root.val, root.val)
        ans = max(temp, leftside+ rightside+ root.val)
        res[0] = max(res[0], ans)
        return temp

    def maxPathSum(self, root) -> int:
        res = [float('-inf')]
        self.solve(root, res)
        return res[0]

