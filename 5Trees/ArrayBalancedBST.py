import heapq
class Node:
    def __init__(self, val=None):
        self.val = val
        self.left = None
        self.right = None

# def find(arr, maxElement, instart, inend):
#     for i in range(instart, inend+1):
#         if arr[i] == maxElement:
#             return i
#     return -1
        
def solve(arr, ans, instart, inend):
    if instart > inend:
        return None
    
    mid = instart + (inend - instart)//2
    element = arr[mid]
    
    ans.append(element)
    root = Node(element)
    
    root.left = solve(arr, ans, instart, mid-1)
    root.right = solve(arr, ans, mid+1, inend)
    return ans 
    
def maximumBinarySeach(arr):
    n = len(arr)
    instart = 0
    inend = n-1
    ans = []
    return solve(arr, ans, instart, inend)
    
print(maximumBinarySeach([1,2,3,4,5,6]))