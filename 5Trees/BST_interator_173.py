# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BSTIterator:

    def __init__(self, root=None):
        self.root = TreeNode(root)
        node = self.root
        self.stack = []
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        node = self.stack.pop()
        val = node.val
        node = node.right
        while node:
            self.stack.append(node)
            node = node.left
        return val

    def hasNext(self) -> bool:
        return bool(self.stack)


obj = BSTIterator(7)
obj.root.left = TreeNode(3)
obj.root.right = TreeNode(15)
obj.root.right.left = TreeNode(9)
obj.root.right.right = TreeNode(20)


print(obj.next())
print(obj.next())
print(obj.hasNext())
print(obj.next())
print(obj.hasNext())
print(obj.next())
print(obj.hasNext())
print(obj.next())
print(obj.hasNext())
