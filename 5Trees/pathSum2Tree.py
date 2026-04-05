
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


def pathSum(root, target, ans, out, sum):
    if root is None:
        return None
    
    sum += root.val 
    out.append(root.val)
    
    if root.left is None and root.right is None:
        if sum == target:
            ans.append(out.copy())
            
    left = pathSum(root.left, target, ans, out, sum)
    right = pathSum(root.right, target, ans, out, sum)
    
    
    out.pop()
    return ans

def solve():
    target = 22
    ans = []
    out = []
    sum = 0
    root = InsertingNode([5,4,8,11,-1,13,4,7,2,-1,-1,5,1])
    return pathSum(root, target, ans, out, sum)
print(solve())
