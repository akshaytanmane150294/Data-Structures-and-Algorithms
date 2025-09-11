

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Bst:
    def __init__(self, root=None):
        self.root = root

    def ConvertBT_To_String(self, root, newstr):
        if root is None:
            return ''

        newstr = str(root.val)
        left = self.ConvertBT_To_String(root.left, newstr)
        right = self.ConvertBT_To_String(root.right, newstr)

        if root.left is None and root.left is None:
            return newstr
        if root.left is None:
            return newstr + "( )" + "(" + right + ")"

        if root.right is None:
            return newstr + "(" + left + ")"
        return newstr + "(" + left + ")" + "(" + right + ")"


obj = Bst()
obj.root = Node(1)
obj.root.left = Node(2)
obj.root.left.left = Node(4)
obj.root.right = Node(3)
newstr = ""
print(obj.ConvertBT_To_String(obj.root, newstr))
