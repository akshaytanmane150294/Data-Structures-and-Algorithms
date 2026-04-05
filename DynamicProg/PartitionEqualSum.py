# Time Complexity: O(n * target) → due to memoization over i and current_sum

# Space Complexity: O(n * target) for the memo dictionary + recursion stack

def solve(nums, idx, ans, subset, target, memo):
    if target == 0:
        ans.append(list(subset))
        return 
    
    if target < 0 or idx == len(nums):
        return False
    
    if (idx, target) in memo:
        return memo[(idx, target)]
         
    subset.append(nums[idx])
    include = solve(nums,idx+1,ans,subset,target - nums[idx], memo)
        
    
    subset.pop()
    exclude = solve(nums,idx+1, ans, subset, target, memo)
    
    memo[(idx, target)] = include or exclude
    
    return memo[(idx,target)]
    
def partitionEqualSum(nums):
    n = len(nums)
    nums.sort()
    total  = sum(nums)
    
    if total%2 != 0:
        return False
    
    target = sum(nums)//2
    ans = []
    subset = []
    memo = {}
    solve(nums, 0, ans, subset, target, memo)
    return ans

# print(partitionEqualSum([1,5,11,5]))


# BottomUp Approach

def partitoinEqualSum(nums):
    nums.sort()
    total  = sum(nums)
    
    if total%2 != 0:
        return False
    
    target = sum(nums)//2
    
    dp = [False] * (target+1)
    dp[0] = True
    
    for num in nums:
        for j in range(target, num-1 ,-1):
            dp[j] = dp[j] or dp[j - num] 
    return dp[target]   
print(partitoinEqualSum([1,5,11,5]))