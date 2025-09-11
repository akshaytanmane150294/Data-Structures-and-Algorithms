

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BT:
    def __init__(self, root=None):
        self.root = root

    def PreorderBT(self, root, maxCount):
        if not root:
            return 0
        res = 1 if root.val >= maxCount else 0

        maxCount = max(maxCount, root.val)

        res += self.PreorderBT(root.left, maxCount)
        res += self.PreorderBT(root.right, maxCount)
        return res

    def CountGoodNodeBT(self, root):
        return self.PreorderBT(root, root.val)


obj = BT()
obj.root = Node(3)
obj.root.left = Node(1)
obj.root.left.left = Node(3)
obj.root.right = Node(4)
obj.root.right.left = Node(3)
obj.root.right.right = Node(5)
print(obj.CountGoodNodeBT(obj.root))
