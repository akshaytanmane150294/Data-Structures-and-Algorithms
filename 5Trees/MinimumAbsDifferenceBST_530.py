

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Bst:

    mindiff = float('inf')

    def __init__(self, root=None):
        self.root = root

    def insertionHelp(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self.insertion(self.root, data)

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
        return root

    def inOrderTraversal(self, root, prev, mindiff):
        if root is None:
            return
        self.inOrderTraversal(root.left, prev, mindiff)

        if prev[0] is not None:
            mindiff[0] = min(mindiff[0], root.val - prev[0].val)

        prev[0] = root
        self.inOrderTraversal(root.right, prev, mindiff)

    def MinimuAbsDiffBST(self, root):
        prev = [None]
        mindiff = [float('inf')]
        self.inOrderTraversal(root, prev, mindiff)
        return mindiff[0]


obj = Bst()
for i in [4, 2, 6, 1, 3]:
    obj.insertionHelp(i)

print(obj.MinimuAbsDiffBST(obj.root))
