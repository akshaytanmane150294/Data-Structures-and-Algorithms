

def countLeafNode(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return countLeafNode(root.left)+countLeafNode(root.right)

def NoncountLeafNode(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 0
    return 1+NoncountLeafNode(root.left)+NoncountLeafNode(root.right)