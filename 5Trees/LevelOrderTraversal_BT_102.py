from collections import deque


class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
    def __init__(self, root=None):
        self.root = root

    # Using BFS
    def LevelOrderTravseral(self, root):
        arr = []
        if root is None:
            return arr
        queue = deque([root])
        while queue:
            newarr = []
            for i in range(len(queue)):
                node = queue.popleft()
                newarr.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            arr.append(newarr)
        return arr


obj = BST()
obj.root = Node(3)
obj.root.left = Node(9)
obj.root.right = Node(20)
obj.root.right.left = Node(15)
obj.root.right.right = Node(7)
print(obj.LevelOrderTravseral(obj.root))
