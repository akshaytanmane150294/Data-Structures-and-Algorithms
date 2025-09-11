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

    def FindPredecessor(self, node):
        while node.right is not None:
            node = node.right
        return node

    def deleteNodeBSt(self, root, key):
        if root is None:
            return None

        if key < root.val:
            root.left = self.deleteNodeBSt(root.left, key)
        elif key > root.val:
            root.right = self.deleteNodeBSt(root.right, key)
        else:
            # This is the case of Leaf Node
            if root.left is None and root.right is None:
                return None

            # Case 1: Node with only   child or no child
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            else:
                # Case 2: 2 Child case
                # Using InOrder Predecessor - Right subTree se Badi value lana
                node = self.FindPredecessor(root.left)
                root.val = node.val

                # Delete node.val
                root.left = self.deleteNodeBSt(root.left, node.val)
        return root


obj = Bst()
for i in [5, 3, 6, 2, 4, 7]:
    obj.insertionHelp(i)

key = 3
obj.deleteNodeBSt(obj.root, key)
