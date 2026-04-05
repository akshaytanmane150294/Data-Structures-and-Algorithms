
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


def heightOfBt(root):
    if root is None:
        return 0
    
    return 1 + max(heightOfBt(root.left), heightOfBt(root.right))
    
def solve():
    root = InsertingNode([1,2,3,4,5,6,7,8,-1,9,-1,10,11,-1,12,-1,-1,-1,13])
    return heightOfBt(root)
print(solve())