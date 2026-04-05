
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


def leftViewTree(root):
    queue = deque([root])
    ans = []
    while queue:
        ans.append(queue[len(queue)-1].val)
        for _ in range(len(queue)):
            temp = queue.popleft()
            if temp.left:
                queue.append(temp.left)
            if temp.right:
                queue.append(temp.right)
    return ans  
# Recursive Method
def leftViewTreeRec(root, level, ans):
    if root is None:
        return
    if level == len(ans):
        ans.append(root.val)
    leftViewTreeRec(root.left, level+1, ans)
    leftViewTreeRec(root.right, level+1, ans)
    return ans

def solve():
    root = InsertingNode([1,2,3,-1,5,-1,4])
    level = 0
    ans = []
    return leftViewTreeRec(root,level,ans)  
print(solve())