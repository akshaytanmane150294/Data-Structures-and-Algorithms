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
    def RightSightView(self, root):
        arr = []
        if root is None:
            return arr
        queue = deque([root])
        while queue:
            newArr = []
            for i in range(len(queue)):
                node = queue.popleft()
                newArr.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            arr.append(newArr[len(newArr)-1])
        return arr

    # Using Preorder Traversal / DFS
    def PreOrderTraversal(self, root, level, result):
        if root is None:
            return None
        if len(result) < level:
            result.append(root.val)

        self.PreOrderTraversal(root.right, level, result)
        self.PreOrderTraversal(root.left, level, result)

    def RightSightViewDFS(self, root):
        level = 1
        result = []
        self.PreOrderTraversal(root, level, result)
        return result


obj = Bst()
obj.root = Node(3)
obj.root.left = Node(9)
obj.root.right = Node(20)
obj.root.right.left = Node(15)
obj.root.right.right = Node(7)
print(obj.RightSightView(obj.root))
