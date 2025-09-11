
from collections import deque


class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Bst:
    def __init__(self, root=None):
        self.root = root

    def insertionHelp(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self.insertion(self.root, data)

    def insertion(self, root, data):
        if data is None:
            return
        if data < root.val:
            if root.left:
                self.insertion(root.left, data)
            else:
                root.left = Node(data)
        else:
            if root.right:
                self.insertion(root.right, data)
            else:
                root.right = Node(data)
        return root

    # BFS

    def sameTreeBFS(self, root, root1):

        if root is None and root1 is None:
            return True

        if root is None or root1 is None:
            return False

        queue = deque([root])
        queue1 = deque([root1])

        while queue and queue1:
            node = queue.popleft()
            node1 = queue1.popleft()
            if node.val != node1.val:
                return False

            if node.left is not None and node1.left is not None:
                queue.append(node.left)
                queue1.append(node1.left)
            elif node.left is not None or node1.left is not None:
                return False

            if node.right is not None and node1.right is not None:
                queue.append(node.right)
                queue1.append(node1.right)
            elif node.right is not None or node1.right is not None:
                return False

        return True

    # Recursion Way
    def isSameTree(self, root, root1):
        if root is None and root1 is None:
            return True
        if root is None or root1 is None:
            return False
        if root.val != root1.val:
            return False
        return self.isSameTree(root.left, root1.left) and self.isSameTree(root.right, root1.right)


obj = Bst()
obj1 = Bst()

obj.root = Node(1)
obj.root.left = Node(2)
obj.root.right = Node(3)

obj1.root = Node(1)
obj1.root.left = Node(2)
obj1.root.right = Node(3)

# obj.root = Node(1)
# obj.root.left = Node(2)

# obj1.root = Node(1)
# obj1.root.left = Node(None)
# obj1.root.right = Node(2)

# print(obj.isSameTree(obj.root, obj1.root))
print(obj.sameTreeBFS(obj.root, obj1.root))
