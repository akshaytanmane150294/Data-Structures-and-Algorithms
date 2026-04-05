
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def find(inorder, target, instart, inend):
    for i in range(instart, inend+1):
        if inorder[i] == target:
            return i
    return -1

def solve(inorder, preorder,instart,inend,idx):
    if instart > inend:
        return None
    
    root = Node(preorder[idx])
    pos = find(inorder, preorder[idx], instart, inend)
        
    root.left = solve(inorder, preorder,instart,pos-1,idx+1)
    root.right = solve(inorder, preorder, pos+1, inend, idx+(pos-instart)+1)
    
    return root


def constructTree(inorder, preorder):
    instart = 0
    inend = len(inorder)-1
    idx = 0
    return solve(inorder, preorder,instart,inend,idx)    
