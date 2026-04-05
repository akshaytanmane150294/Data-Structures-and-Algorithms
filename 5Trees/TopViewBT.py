
from collections import deque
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




def find(root, pos, l, r):
    if root is None:
        return
    
    l[0] = min(pos, l[0])
    r[0] = max(pos, r[0])
    find(root.left, pos-1, l, r)
    find(root.right, pos+1, l, r)
    
def topViewBT(root):
    l = [0]
    r = [0]
    find(root, 0, l, r)
    left = l[0]
    right = r[0]
    
    ans = [0]*(right-left+1)
    filled = [0]*(right-left+1)
    
    queue = deque([root])
    queueidx = deque([-1*left])
    
    map = set()
    while queue:
        temp = queue.popleft()
        pos = queueidx.popleft()
            
        if filled[pos] != 1 or pos in map:
            filled[pos] = 1
            ans[pos] = temp.val
            map.add(pos)
        
        if temp.left:
            queue.append(temp.left)
            queueidx.append(pos-1)
        
        if temp.right:
            queue.append(temp.right)
            queueidx.append(pos+1)
    return ans


def topviewBFS(root):
    res = []
    queue = deque([(root, 0)])
    hsh = {}
    while queue:
        temp, pos = queue.popleft()
        
        if pos not in hsh:
            hsh[pos] = temp.val
        
        if temp.left:
            queue.append((temp.left, pos-1))
        
        if temp.right:
            queue.append((temp.right, pos+1))

    for pos in sorted(hsh.keys()):
        res.append(hsh[pos])
    return res


def solve():
    root = InsertingNode([10, 20, 30, 40, 60, 90, 100])
    return topViewBT(root)  
print(solve())