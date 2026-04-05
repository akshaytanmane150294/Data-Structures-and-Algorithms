


#using dp
def houseRobber(nums):
    n = len(nums)
    if n == 1:
        return nums[0]
    
    dp = [0] *n
    dp[0] = nums[0]
    dp[1] = max(nums[0],nums[1])
    for i in range(2, len(nums)):
        dp[i] = max(dp[i-1], nums[i]+ nums[i-2])
    return dp[n-1]
        
# print(houseRobber([1,2,3,1]
# ))

# simple way space opatimized

def houseRobber(nums):
    n = len(nums)
    if n == 1:
        return [0]
    prev1 = 0
    prev2 = 0
    for val in nums:
        curr = max(prev1, val+prev2)
        prev2 = prev1
        prev1 = curr
    return prev1
print(houseRobber([1,2,3,1]))