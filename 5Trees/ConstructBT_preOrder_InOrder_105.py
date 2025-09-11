

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def solve(self, preorder, inorder, start, end, idx):
        if start > end:
            return None
        root = Node(preorder[idx[0]])
        i = start

        while i <= end:
            if inorder[i] == root.val:
                break
            i += 1
        idx[0] += 1
        root.left = self.solve(preorder, inorder, start, i-1, idx)
        root.right = self.solve(preorder, inorder, i+1, end, idx)
        return root

    def BTPreorderInorder(self, preorder, inorder):
        n = len(preorder)
        idx = [0]
        return self.solve(preorder, inorder, 0, n-1, idx)


obj = Node()
print(obj.BTPreorderInorder([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]))
