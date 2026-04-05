
def MorrisTraversalpost(root):
    ans = []
    while root:
        if root.right is None:
            ans.append(root.val)
            root = root.left
        else:
            curr = root.right
            while curr.left and curr.left != root:
                curr = curr.left
            
            if curr.left is None:
                ans.append(root.val)
                curr.left = root
                root = root.right
            else:
                curr.left = None
                root = root.left
    ans.reverse()
    return ans