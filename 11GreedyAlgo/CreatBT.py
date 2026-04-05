



class Node:
    def __init__(self, key):
        self.val = key
        self.right = None
        self.left = None
        
from collections import deque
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
# InsertingNode([1,2,3,4,5,-1,6])

################# DFS ################

class Node:
    def __init__(self, key):
        self.val = key
        self.right = None
        self.left = None
        
def BinaryTree():
    val = int(input())
    
    if val == -1:
        return None
    temp = Node(val)
    
    print("Enter a left child of :{}".format(val))
    temp.left = BinaryTree()
    
    print("Enter a right child of : {}".format(val))
    temp.right = BinaryTree()
    return temp

def CreateBT():
    print("Enter the root Node:",end=" ")
    root = BinaryTree()
    return root
print(CreateBT())    



