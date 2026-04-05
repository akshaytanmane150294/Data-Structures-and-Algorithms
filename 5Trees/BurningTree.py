
from collections import deque
class Node:
    def __init__(self, val=None):
        self.val = val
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


def BurnTree(root,timer, Target):
    if root is None:
        return 0
    if root.val == Target:
        return -1

    left = BurnTree(root.left, timer, Target)
    right = BurnTree(root.right, timer, Target)
    
    if left < 0:
        timer[0] = max(timer[0], abs(left)+right)
        return left-1
    if right < 0:
        timer[0] = max(timer[0], abs(right)+left)
        return right-1

    return 1 + max(left, right)

def find(root, target, burnnode):
    if root is None:
        return
    
    if root.val == target:
        burnnode[0] = root
        return
    find(root.left, target, burnnode)
    find(root.right, target, burnnode)
    
def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left),height(root.right))

def solve(target):
    root = InsertingNode([1,5,3,-1,4,10,6,9,2])
    timer = [0]
    BurnTree(root, timer, target)
    burnnode = [Node()]
    find(root, target, burnnode)
    high = height(burnnode[0])-1
    return max(timer[0], high)
print(solve(3))
