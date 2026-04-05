
class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
def insertion(root, data):
    if root is None:
        temp = Node(data)
        return temp
    else:
        if root.val > data:
            root.left = insertion(root.left, data)
        else:
            root.right = insertion(root.right, data)
    return root

def solve(root, totalsum):
    if root is None:
        return 0
    solve(root.right, totalsum)
    root.val += totalsum[0]
    totalsum[0] = root.val
    solve(root.left, totalsum)
    return root

from collections import deque
def bstBfs(root, height):
    queue = deque([root]) 
    ans = []
    while queue :
        for _ in range(len(queue)):
            node = queue.popleft()
            
            if node is None:
                ans.append(None)
                continue
                
            ans.append(node.val)

            if node.left:
                queue.append(node.left)
            else:
                queue.append(None)

            if node.right:
                queue.append(node.right)
            else:
                queue.append(None)
    return ans

def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))
            
def Insertion():
    arr = [4,1,6,0,2,5,7,3,8]
    root = None
    for val in arr:
        root = insertion(root,val)
        
    totalsum = [0]
    solve(root, totalsum)
    heighttree = height(root)
    bstBfs(root, heighttree)
print(Insertion())