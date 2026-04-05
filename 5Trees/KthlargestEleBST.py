

class Node:
    def __init__(self, val=None, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def solve(root, k, ans):
    if root is None:
        return
     
    solve(root.right, k, ans)
    
    k[0] -= 1
    if k[0] >= 0:
        ans[0] = root.val
    if k[0] <= 0:
        return 
    return solve(root.left, k, ans)

def kthLargest(root,k):
    ans = [0]
    solve(root, [k], ans)
    return ans[0]

root = Node(30)
root.left = Node(20)
root.right = Node(40)

root.left.right = Node(24)
root.left.left = Node(6)

root.right.left = Node(36)
root.right.right = Node(50)

root.right.right.left = Node(45)
print(kthLargest(root,3))
