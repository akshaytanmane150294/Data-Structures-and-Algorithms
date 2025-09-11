"""
Memoization code 

"""


def canPartition(nums):
    sum = 0
    n = len(nums)

    def subsetSum(nums, n, sum, dp):
        if dp[n][sum] != -1:
            return dp[n][sum]

        if (nums[n-1] <= sum):
            dp[n][sum] = subsetSum(
                nums, n-1, sum-nums[n-1], dp) or subsetSum(nums, n-1, sum, dp)
            return dp[n][sum]
        else:
            dp[n][sum] = subsetSum(nums, n-1, sum, dp)
            return dp[n][sum]

    for i in nums:
        sum += i
    if sum % 2 != 0:
        return False
    sum = int(sum/2)

    dp = [[-1 for _ in range(sum+1)] for _ in range(n+1)]
    for i in range(n+1):
        dp[i][0] = True
    for i in range(sum+1):
        dp[0][i] = False

    return subsetSum(nums, n, sum, dp)


print(canPartition([1, 2, 5]))
# print(canPartition([1, 5, 11, 5]))
"""
With out Memoization

"""

# def canPartition(nums):
#     sum = 0
#     n = len(nums)

#     def subsetSum(nums, n, sum):
#         if n == 0:
#             return False
#         if sum == 0:
#             return True
#         if (nums[n-1] <= sum):
#             return subsetSum(nums, n-1, sum-nums[n-1]) or subsetSum(nums, n-1, sum)
#         else:
#             return subsetSum(nums, n-1, sum)

#     for i in nums:
#         sum += i
#     if sum % 2 != 0:
#         return False
#     sum = int(sum/2)

#     return subsetSum(nums, n, sum)


# # print(canPartition([1, 2, 5]))
# print(canPartition([1, 5, 11, 5]))
