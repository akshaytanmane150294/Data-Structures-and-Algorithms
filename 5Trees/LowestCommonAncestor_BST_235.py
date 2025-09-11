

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

    def LowestCommonAnce(self, root, p, q):
        if root is None:
            return None
        if (root.val == p or root.val == q):
            return root.val

        leftn = self.LowestCommonAnce(root.left, p, q)
        rightn = self.LowestCommonAnce(root.right, p, q)

        if (leftn is not None and rightn is not None):
            return root.val

        if leftn is not None:
            return leftn
        return rightn


obj = Bst()

for i in [6, 2, 8, 0, 4, 7, 9, 3, 5]:
    obj.insertionHelp(i)
print(obj.LowestCommonAnce(obj.root, p=2, q=4))
