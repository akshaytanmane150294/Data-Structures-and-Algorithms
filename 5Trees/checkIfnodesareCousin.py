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

def parent(root, a, b):
    if root is None:
        return 0
    
    if root.left and root.right:
        if root.left.val == a and root.right.val == b:
            return 1
        if root.left.val == b and root.right.val == a:
            return 1
    return parent(root.left, a, b) or parent(root.right, a, b)

def IsCousin(root,a,b):
    queue = deque([root])
    l1 = -1
    l2 = -1
    level = 0
    while queue:
        for _ in range(len(queue)):
            temp = queue.popleft()
            
            if temp.val == a:
                l1 = level

            if temp.val == b:
                l2 = level
                
            if temp.left:
                queue.append(temp.left)
            if temp.right:
                queue.append(temp.right)
                
        level +=1
        
        if l1 != l2:
            return False
        if l1 != -1 and l2 != -1:
            break
    return not parent(root, a, b)

def solve():
    root = InsertingNode([1,2,3,4,-1,-1,-1])
    return IsCousin(root, 4, 3)  
print(solve())