
def solve(idx, k,  target, ans, out):
    if target < 0:
        return
    
    if len(out) > k: # teen chahiye output me char chahiye 
        return
    
    if len(out) == k and target == 0:
        ans.append(out.copy())
        return
    
    for i in range(idx,10): # only 9 value ke ander 
        out.append(i)
        solve(i+1, k, target-i, ans, out) # hamesa i+1
        out.pop()
    return ans       

def combinations(k, target):
    # arr = []
    # for i in range(1, 10):
    #     arr.append(i)
    ans = []
    out = []
    return solve( 1, k, target, ans, out)
print(combinations(3, 9))