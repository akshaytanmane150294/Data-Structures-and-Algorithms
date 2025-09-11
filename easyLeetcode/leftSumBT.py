class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BT:
    def __init__(self, root=None):
        self.root = root

    def solve(self, root, result):
        # if root:
        #     if root.left:
        #         result[0] += root.left.val
        #         leftsub = self.solve(root.left, result)
        #     if root.right:
        #         rightsub = self.solve(root.right, result)
        # return result[0]

        if root:
            if root.left and not root.left.left and not root.left.right:
                result[0] += root.left.val
            leftsub = self.solve(root.left, result)
            rightsub = self.solve(root.right, result)
        return result[0]

    def sumOfLeftLeaves(self, root):
        if root is None:
            return root
        result = [0]
        return self.solve(root, result)


obj = BT()
obj.root = TreeNode(3)
obj.root.left = TreeNode(9)
obj.root.right = TreeNode(20)
obj.root.right.left = TreeNode(15)
obj.root.right.right = TreeNode(7)
print(obj.sumOfLeftLeaves(obj.root))
