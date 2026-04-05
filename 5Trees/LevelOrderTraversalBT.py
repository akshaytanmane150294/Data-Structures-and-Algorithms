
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


def LevelOrderTraversalBT(root):
    queue = deque([root])
    res = []
    while queue:
        for _ in range(len(queue)):
            temp = queue.popleft()
            print(temp.val)
            res.append(temp.val)
            if temp.left:
                queue.append(temp.left)
            
            if temp.right:
                queue.append(temp.right)
    return res            
root = InsertingNode([1,2,3,4,5,-1,6])
LevelOrderTraversalBT(root)