
class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Bst:
    def __init__(self, root=None):
        self.root = root

    def insertionCheckRoot(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            return self.insertion(self.root, data)

    def insertion(self, root, data):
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

    def InvertBinaryTreeRec(self, root):
        if root is None:
            return root
        else:
            left = self.InvertBinaryTreeRec(root.left)
            right = self.InvertBinaryTreeRec(root.right)
            temp = root.left
            root.left = root.right
            root.right = temp
        return root

    def InvertBinaryTree(self, root):
        if root is None:
            return root
        else:
            return self.InvertBinaryTreeRec(root)

    # Iterative Way or BFS
    def InvertUsingQueueBFS(self, root):
        if root is None:
            return root
        queue = []
        queue.append(root)
        while queue:
            node = queue.pop(0)
            if node != None:
                queue.append(node.left)
                queue.append(node.right)
                temp = node.left
                node.left = node.right
                node.right = temp
        return root

    def PrintInorder(self, root):
        if root:
            print(root.val, end='->')
            self.PrintInorder(root.left)
            self.PrintInorder(root.right)


obj = Bst()
for i in [4, 2, 7, 1, 3, 6, 9]:
    obj.insertionCheckRoot(i)
# obj.InvertBinaryTree(obj.root)
obj.InvertUsingQueueBFS(obj.root)
obj.PrintInorder(obj.root)
