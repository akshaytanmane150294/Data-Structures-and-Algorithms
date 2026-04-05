import heapq
class Node:
    def __init__(self, val=None):
        self.val = val
        self.left = None
        self.right = None

def find(arr, maxElement, instart, inend):
    for i in range(instart, inend+1):
        if arr[i] == maxElement:
            return i
    return -1
        
def solve(arr, sortedarr, instart, inend):
    if instart > inend:
        return None
    
    maxElement = max(arr[instart:inend+1])
    root = Node(maxElement)
    pos = find(arr, maxElement, instart, inend)
    
    root.left = solve(arr, sortedarr, instart, pos-1)
    root.right = solve(arr, sortedarr, pos+1, inend)
    
    return root 
    
def maximumBinarySeach(arr):
    n = len(arr)
    instart = 0
    inend = n-1
    maxHeap = []
    solve(arr, maxHeap, instart, inend)
    
print(maximumBinarySeach([1,2,3,4,5,6]))