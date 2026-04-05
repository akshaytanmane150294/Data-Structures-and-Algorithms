def morrisTraversal(root):
    ans = []
    if root.left is None:
        ans.append(root.val)
        root = root.right
    else:
        curr = root.left
        while curr.right and curr.right != root:
            curr = curr.right
        
        if curr.right is None:
            curr.right = root
            root = root.left
        else:
            curr.right = None
            ans.append(root.val)
            root = root.right
    return ans
            
        

