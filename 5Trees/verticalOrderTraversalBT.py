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
    
from collections import defaultdict
def verticalOrderBT(root):
    l = [0]
    r = [0]
    
    find(root, 0, l, r)
    
    right = r[0]
    left = abs(l[0])
    
    positivearr = defaultdict(list)
    negativearr = defaultdict(list)
    
    queue = deque([root])
    queidx = deque([0])
    level = 0
    while queue:
        for _ in range(len(queue)):
            temp = queue.popleft()
            pos = queidx.popleft()

            if pos >= 0:
                positivearr[pos].append((temp.val, level))
            else:
                negativearr[pos].append((temp.val, level))
            
            if temp.left:
                queue.append(temp.left)
                queidx.append(pos-1)
            
            if temp.right:
                queue.append(temp.right)
                queidx.append(pos+1)
        level += 1
    ans = []
    
    for key, values in reversed(negativearr.items()):
        resneg = []
        values.sort(key=lambda x: (x[1], x[0]))
        for val in values:    
            resneg.append(val[0])
        ans.append(resneg)
    
    for key,values in positivearr.items():
        respos = []
        values.sort(key=lambda x: (x[1], x[0]))
        for val in values:    
            respos.append(val[0])       
        ans.append(respos)
        
    return ans
        
def solve():
    root = InsertingNode([3,1,4,0,2,2]) 
    return verticalOrderBT(root)
print(solve()) 