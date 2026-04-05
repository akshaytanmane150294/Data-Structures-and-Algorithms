

def solve(nums,idx,ans,subsets):
    if idx >= len(nums):
        if subsets not in ans:
            ans.append(list(subsets))
        return
    
    subsets.append(nums[idx])
    # single element take
    solve(nums,idx+1,ans,subsets)
    
    subsets.pop()
    # Exclusion
    solve(nums,idx+1,ans,subsets)
    return ans
    
    
def subset2(nums):
    ans = []
    subsets = []
    idx = 0
    solve(nums,idx,ans,subsets)
    return ans
print(subset2([0]))