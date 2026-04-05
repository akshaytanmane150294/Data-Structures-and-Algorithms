
def solve( nums, i, j):
    if i >= j:
        return 0

    maxCount = 0
    for k in range(i, j):
        tempAns = solve(nums, i, k) + solve(nums, k+1, j) + nums[i-1]* nums[k] * nums[j]
        if tempAns > maxCount:
            maxCount = tempAns
    return maxCount

def maxCoins(nums) -> int:
    n = len(nums)
    
    nums1 = [0]*(n+2)
    m = len(nums1)
    nums1[0] = 1
    nums1[m-1] = 1
    for i in range(1, len(nums)+1):
        nums1[i] = nums[i-1]
    i = 1
    j = m-1
    return solve(nums1,i,j)
print(maxCoins([3,1,5,8]))