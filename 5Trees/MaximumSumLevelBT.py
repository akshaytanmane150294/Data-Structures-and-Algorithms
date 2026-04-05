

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



import heapq
from collections import deque

def maxLevelSum(root) -> int:
    queue = deque([root])
    level = 1
    
    maxHeap = []
    while queue:
        sumCount = 0
        for _ in range(len(queue)):
            temp = queue.popleft()
            sumCount += temp.val
            
            if temp.left:
                queue.append(temp.left)
            
            if temp.right:
                queue.append(temp.right)
                
        heapq.heappush(maxHeap, (-sumCount, level))
        level += 1
    return maxHeap[0][1]
    

def solve():
    root = InsertingNode([1,7,0,7,-8,-1,-1])
    return maxLevelSum(root)
print(solve())