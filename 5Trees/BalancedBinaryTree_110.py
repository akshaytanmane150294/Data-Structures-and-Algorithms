
class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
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
                self.insertion(root.left)
            else:
                root.left = Node(data)
        else:
            if root.right:
                self.insertion(root.right)
        return root
    # 1st Approach
    # def heightOfBinaryTree(self, root):
        if root is None:
            return 0
        left = self.heightOfBinaryTree(root.left)
        right = self.heightOfBinaryTree(root.right)
        if left == -1 or right == -1:
            return -1
        if abs(left-right) > 1:
            return -1
        return max(left, right)+1

    # def balancedBinaryTree(self, root):
        if root is None:
            return True
        height = self.heightOfBinaryTree(root)
        if height == -1:
            return False
        return True
    # 2nd Approach

    def heightBinaryTree(self, root):
        if root is None:
            return 0
        else:
            return max(self.heightBinaryTree(root.left), self.heightBinaryTree(root.right))+1

    def inorderUtil(self, root, result):
        if root:
            # Pura left me ja rha hai
            self.inorderUtil(root.left, result)

            # Wha se max height nikal rha yha per left or right ki
            left = self.heightBinaryTree(root.left)
            right = self.heightBinaryTree(root.right)

            if abs(left-right) > 1:
                result[0] = result[0] and False

            # Pura right me ja rha hai
            self.inorderUtil(root.right, result)

    def balancedBinarytree(self, root):
        if root is None:
            return True
        result = [True]
        self.inorderUtil(root, result)
        return result[0]


obj = BST()
# obj.root = Node(3)
# obj.root.left = Node(9)
# obj.root.right = Node(20)
# obj.root.right.left = Node(15)
# obj.root.right.right = Node(7)
# print(obj.balancedBinarytree(obj.root))

obj.root = Node(1)
obj.root.left = Node(2)
obj.root.left.right = Node(3)

obj.root.right = Node(2)

obj.root.left.left = Node(3)
obj.root.left.left.right = Node(4)
obj.root.left.left.left = Node(4)
print(obj.balancedBinarytree(obj.root))
