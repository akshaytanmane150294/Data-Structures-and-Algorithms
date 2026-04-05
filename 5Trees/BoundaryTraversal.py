
def leftSubtree(root, ans):
    if root is None or (root.left is None and root.right is None):
        return 
    ans.append(root.val)
    if root.left:
        leftSubtree(root.left,ans)
    else:
        leftSubtree(root.right,ans)
        
def leafnodes(root, ans):
    if root is None :
        return 
    if root.left is None and root.right is None:
        ans.append(root.val)
        return
    leafnodes(root.left, ans)
    leafnodes(root.right, ans)
    
def rightSubtree(root, ans):
    if root is None or (root.left is None and root.right is None):
        return 
    
    if root.right:
        rightSubtree(root.right,ans)
    else:
        rightSubtree(root.left,ans)
    # Reverse Order me push krna
    # Post order Traversal 
    ans.append(root.val)    
              
def BoundaryTraversal(root):
    ans = []
    ans.append(root.val)
    leftSubtree(root.left, ans)
    if root.left or root.right:
        leafnodes(root, ans)
    rightSubtree(root.right, ans)
    return ans
