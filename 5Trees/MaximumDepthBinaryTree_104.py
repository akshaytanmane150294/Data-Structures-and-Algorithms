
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

    # Recursive Way
    def maximumDepthBinaryTree(self,root):
        if root is None:
            return 0
        else:
            left = self.maximumDepthBinaryTree(root.left)
            right = self.maximumDepthBinaryTree(root.right)
            return 1+max(left,right)

    # Iterative way Or BFS
    def maxDepthBinaryBFS(self,root):
        if root is None:
            return 0
        
        count = 0
        queue = deque([root])
        while queue:
            for i in range(len(queue)):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            count += 1
        return count
    
    
obj = Bst()
for i in [3,9,20,None,None,15,7]:
    obj.insertionHelp(i)
print(obj.maximumDepthBinaryTree(obj.root))