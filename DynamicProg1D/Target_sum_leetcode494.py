
def findTargetSumWays(nums, target):
    n = len(nums)
    sum = 0

    def countSubset(nums, n, sum, dp):
        if dp[n][sum] != -1:
            return dp[n][sum]
        if (n == 0) and (sum > 0):
            return 1
        elif (n == 1):
            if (sum == 0):
                if (nums[0] == 0):
                    return 2
                else:
                    return 1
            else:
                if (nums[0] == sum):
                    return 1
                else:
                    return 0
        elif (n == 0) and (sum == 0):
            return 1
        if (nums[n-1] <= sum):
            dp[n][sum] = countSubset(
                nums, n-1, sum-nums[n-1], dp) + countSubset(nums, n-1, sum, dp)
            return dp[n][sum]
        else:
            dp[n][sum] = countSubset(nums, n-1, sum, dp)
            return dp[n][sum]

    for i in nums:
        sum += i
    if (sum < abs(target)) or (target + sum) % 2 != 0:
        return 0
    sum = int((sum+target)/2)
    dp = [[-1 for _ in range(sum+1)] for _ in range(n+1)]
    return countSubset(nums, n, sum, dp)


# nums = [1, 1, 1, 1, 1]
# target = 3
nums = [1]
target = 1
print(findTargetSumWays(nums, target))
