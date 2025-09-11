class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BT:
    def __init__(self, root=None):
        self.root = root
        self.maxDepth = -1
        self.bottomleft = 0

    # Using DFS
    def DFS(self, root, currdepth):
        if root is None:
            return
        if currdepth > self.maxDepth:
            self.maxDepth = currdepth
            self.bottomleft = root.val
        self.DFS(root.left, currdepth+1)
        self.DFS(root.right, currdepth+1)

    def findBottomLEFTtree(self, root):
        self.DFS(root, 0)
        return self.bottomleft


obj = BT()
obj.root = Node(2)
obj.root.left = Node(1)
obj.root.right = Node(3)
print(obj.findBottomLEFTtree(obj.root))
