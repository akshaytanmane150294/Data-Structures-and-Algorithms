

class TreeNode:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Codec:
    def __init__(self, root=None):
        self.root = root

    def serialize(self, root):
        if root is None:
            return "None"
        leftsubtree = self.serialize(root.left)
        rightsubtree = self.serialize(root.right)
        return str(root.val) + "," + leftsubtree + "," + rightsubtree

    def deserialize(self, data):
        arr = data.split(',')
        queue = []
        for i in range(len(arr)):
            queue.append(arr[i])
        root = self.solveDeserialize(queue)
        return root

    def solveDeserialize(self, queue):
        if len(queue) == 0:
            return None
        peek = queue.pop(0)
        if peek == 'None':
            return None
        root = TreeNode(int(peek))
        root.left = self.solveDeserialize(queue)
        root.right = self.solveDeserialize(queue)
        return root


obj = Codec()
obj.root = TreeNode(1)
obj.root.left = TreeNode(2)
obj.root.right = TreeNode(3)
obj.root.right.left = TreeNode(4)
obj.root.right.right = TreeNode(5)

newStrdata = obj.serialize(obj.root)
obj.deserialize(newStrdata)
