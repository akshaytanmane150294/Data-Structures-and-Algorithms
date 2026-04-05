from collections import deque
class Node:
    def __init__(self, key):
        self.val = key
        self.right = None
        self.left = None

def InsertingNode(arr):
    root = Node(arr[0])
    queue = deque([root])
    idx = 1
    
    while len(queue) > 0 and idx < len(arr):
        temp = queue.popleft()
        
        if idx < len(arr):
            first = arr[idx]
        if idx+1 < len(arr):
            second = arr[idx+1]
        
        if first != -1:
            temp.left = Node(first)
            queue.append(temp.left)
            
        if second != -1:
            temp.right = Node(second)
            queue.append(temp.right)
            
        idx += 2
    return root


def find(root, pos, l):
    if root is None:
        return 
    l[0] = max(pos, l[0])
    find(root.left, pos+1, l)
    find(root.right, pos, l)
    
def diagonalTrav(root, pos, ans):
    if root is None:
        return
    ans[pos].append(root.val)
    diagonalTrav(root.left, pos+1, ans)
    diagonalTrav(root.right, pos, ans)
    return ans

def verticalOrderBT(root):
    l = [0]
    find(root, 0, l)
    left = l[0]
    ans = {i:[] for i in range(left+1)}
    diagonalTrav(root, 0, ans)
    res = []
    for values in ans.values():
        for val in values:
           res.append(val) 
    return res    
    
    
def solve():
    root = InsertingNode([8, 3, 10, 1, 6, -1, 14, -1, -1, 4, 7, 13]) 
    return verticalOrderBT(root)
print(solve()) 