

class BinarySearchTree:
    def __init__(self, key=None, left=None, right=None):
        self.key = key
        self.left = left
        self.right = right

    def insertion(self, data):
        if self.key is None:
            self.key = data
            return

        if data < self.key:
            if self.left:
                self.left.insertion(data)
            else:
                self.left = BinarySearchTree(data)
        else:
            if self.right:
                self.right.insertion(data)
            else:
                self.right = BinarySearchTree(data)

    def inOrderPrint(self):
        if self.left:
            self.left.inOrderPrint()
        print(self.key, end=' ')
        if self.right:
            self.right.inOrderPrint()

    # 2Nd approach leetcode or alag se Node bna ke

    # def printInOrder(self, root):
    #     if root:
    #         self.printInOrder(root.left)
    #         print(root.val, end="->")
    #         self.printInOrder(root.right)


obj = BinarySearchTree()
for i in [10, 5, 20, 3, 7, 15]:
    obj.insertion(i)
obj.inOrderPrint()
