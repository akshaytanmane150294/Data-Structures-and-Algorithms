# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self, root, maxValue):
        # Base condition:
        if root is None:
            return 0

        # Check curr node is fit for good node
        if root.val >= maxValue:
            good = 1
        else:
            good = 0

        # Update new max node till now
        newmaxValue = max(maxValue, root.val)

        # DFS 
        good += self.solve(root.left, newmaxValue)
        good += self.solve(root.right, newmaxValue)

        return good

    def goodNodes(self, root) -> int:
        return self.solve(root, root.val)
        