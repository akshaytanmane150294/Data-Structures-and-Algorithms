
class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BST:
    def __init__(self, root=None):
        self.root = root

    def ConvertedSortedBST(self, arr):
        if not arr:
            return None
        n = len(arr)
        mid = n//2
        root = Node(arr[mid])
        root.left = self.ConvertedSortedBST(arr[0:mid])
        root.right = self.ConvertedSortedBST(arr[mid+1:n])
        return root


obj = BST()
obj.ConvertedSortedBST([-10, -3, 0, 5, 9])
