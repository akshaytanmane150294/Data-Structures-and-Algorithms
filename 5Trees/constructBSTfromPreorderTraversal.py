
class Node:
    def __init__(self, val = None):
        self.val = val
        self.left = None
        self.right = None

def find(arr, ele, instart, inend):
    for i in range(instart+1, inend+1):
        if arr[i] > ele:
            return i
    return -1

def solve(arr, instart, inend):
    if instart > inend:
        return None
    
    ele = arr[instart]
    root = Node(ele)
    
    pos = find(arr, ele, instart, inend)
    
    if pos == -1:
        root.left = solve(arr, instart + 1, inend)
        root.right = None
    else:
        root.left = solve(arr, instart+1, pos-1)
        root.right = solve(arr, pos, inend)
    return root

def constructBStfromPre(arr):
    n = len(arr)
    instart = 0
    inend = n-1
    return solve(arr, instart, inend)


###### 2nd method ##########
def constBST(arr, idx, lower, upper):
    if idx[0] == len(arr) or arr[idx[0]] < lower or arr[idx[0]] > upper:
        return None
    
    root = Node(arr[idx[0]])
    idx[0] += 1
    
    root.left = constBST(arr, idx, lower, root.val)
    root.right = constBST(arr, idx, root.val, upper)
    return root

def main(arr):
    lower = float('-inf')
    upper = float('inf')
    return constBST(arr, [0], lower, upper)


print(main([8,5,1,7,10,12]))