class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Bst:

    def __init__(self, root=None):
        self.root = root
        self.maxPath = 0

    def solve(self, root, steps, goleft):
        if root is None:
            return
        self.maxPath = max(self.maxPath, steps)
        if goleft == True:
            self.solve(root.left, steps+1, False)
            self.solve(root.right, 1, True)
        else:
            self.solve(root.right, steps+1, True)
            self.solve(root.left, 1, False)

    def LongestZigZagpathBt(self, root):
        self.solve(root, 0, True)
        self.solve(root, 0, False)
        return self.maxPath

    # Approach 2
    def solve2(self, root, l, r):
        if root is None:
            return
        self.maxPath = max(self.maxPath, l, r)
        self.solve2(root.left, r+1, 0)
        self.solve2(root.right, 0, l+1)

    def longestZigZag(self, root) -> int:
        self.solve2(root, 0, 0)
        return self.maxPath


obj = Bst()
obj.root = Node(1)
obj.root.right = Node(1)

obj.root.right.left = Node(1)
obj.root.right.right = Node(1)

obj.root.right.right.left = Node(1)
obj.root.right.right.right = Node(1)

obj.root.right.right.left.right = Node(1)
obj.root.right.right.left.right.right = Node(1)
print(obj.LongestZigZagpathBt(obj.root))
