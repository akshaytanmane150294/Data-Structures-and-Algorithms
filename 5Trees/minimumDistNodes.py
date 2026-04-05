
def solve(root, prev):
    if root is None:
        return
    solve(root.left)
    ans = min(ans, root.val - prev[0])
    prev[0] = root.val
    solve(root.right, prev)
    return ans
    
def minDistNodes(root):
    prev = [float('-inf')]
    return solve(root, prev)