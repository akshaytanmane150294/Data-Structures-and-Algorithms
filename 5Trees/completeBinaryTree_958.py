from collections import deque


class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Bst:
    def __init__(self, root=None):
        self.root = root

    def completeBinaryTreeBFS(self, root):
        queue = deque([root])
        past = False
        while queue:
            node = queue.popleft()
            if node.val == None:  # if not node.val: or if node is None:
                past = True       # Ye chalta hai leetcode me
            else:
                if past == True:
                    return False
                queue.append(node.left)
                queue.append(node.right)
        return True

    # Tree ka Nodes ka count
    def TotalNodes(self, root):
        if root is None:
            return 0
        return 1 + self.TotalNodes(root.left) + self.TotalNodes(root.right)

    # DFS Through index Nikalna
    def dfs(self, root, i, totalCountNodes):
        if root is None:
            return True
        if i > totalCountNodes:
            return False
        return self.dfs(root.left, 2*i, totalCountNodes) and self.dfs(root.right, 2*i+1, totalCountNodes)

    def completeBinaryTreeDFS(self, root):
        totalCountNodes = self.TotalNodes(root)
        i = 1
        return self.dfs(root, i, totalCountNodes)


obj = Bst()
obj.root = Node(1)
obj.root.left = Node(2)
obj.root.left.left = Node(4)
obj.root.left.right = Node(5)
obj.root.right = Node(3)
obj.root.right.left = Node(None)
obj.root.right.right = Node(6)
print(obj.completeBinaryTreeDFS(obj.root))
