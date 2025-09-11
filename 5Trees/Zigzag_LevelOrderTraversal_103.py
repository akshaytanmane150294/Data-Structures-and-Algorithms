

from collections import deque


class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Bst:
    def __init__(self, root=None):
        self.root = root

    # Using BFS
    def zigzagLevelOrder(self, root):
        arr = []
        if root is None:
            return arr
        queue = deque([root])
        count = 0
        while queue:
            newarr = []
            for i in range(len(queue)):
                node = queue.popleft()
                newarr.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            if count % 2 == 0:
                arr.append(newarr)
                count += 1
            else:
                arr.append(newarr[::-1])
                count += 1
        return arr


obj = Bst()
obj.root = Node(3)
obj.root.left = Node(9)
obj.root.left.left = Node(1)
obj.root.left.right = Node(4)

obj.root.right = Node(20)
obj.root.right.left = Node(15)
obj.root.right.right = Node(7)
print(obj.zigzagLevelOrder(obj.root))
