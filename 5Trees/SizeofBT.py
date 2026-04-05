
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

# 1st Method
def SizeofBT(root, count):
    
    if root is None:
        return
    
    count[0] += 1
    SizeofBT(root.left, count)
    SizeofBT(root.right, count)
    return count[0]

# 2nd Method
def preOrderBT(root):
    if root is None:
        return 0
    return root.val + preOrderBT(root.left) + preOrderBT(root.right)

# 1nd method
def SumofBT(root, sum):
    if root is None:
        return
    
    sum[0] += root.val
    SumofBT(root.left, sum)
    SumofBT(root.right, sum)
    return sum[0]

# 2nd method
def sumOFBt(root):
    if root is None:
        return 0
    return root.val + SumofBT(root.left) + SumofBT(root.right)


# Balance Tree
def height(root, valid):
    if root is None:
        return 0
    
    l = height(root.left, valid)
    r = height(root.right, valid)
    
    if abs(l-r) > 1:
        valid[0] = 0
    return 1 + max(l, r)

def isBalance():
    root = InsertingNode([1,2,3,4,5,6,7])
    valid = [1]
    height(root, valid)
    return valid[0] 
   
print(isBalance())
