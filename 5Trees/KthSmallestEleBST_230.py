

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
    def __init__(self, root=None):
        self.root = root
        self.count = [0]
        self.val = [0]

    def KthSmallestElementBST(self, root, count, val, k):
        if root.left:
            self.KthSmallestElementBST(root.left, count, val, k)

        count[0] += 1
        if count[0] == k:
            val[0] = root.val
            return
        if root.right:
            self.KthSmallestElementBST(root.right, count, val, k)
        return val[0]


obj = BST()

obj.root = Node(3)
obj.root.left = Node(1)
obj.root.right = Node(4)
obj.root.left.right = Node(2)
print(obj.KthSmallestElementBST(obj.root, obj.count, obj.val, 1))
