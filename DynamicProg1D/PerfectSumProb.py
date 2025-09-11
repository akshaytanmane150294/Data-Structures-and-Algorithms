def perfectSum(nums, n, sum):
    mod = 1000000007

    def countSum(nums, n, sum, dp):
        if dp[n][sum] != -1:
            return dp[n][sum]

        if (n == 0) and (sum > 0):
            return 0
        elif (n == 1):
            if (sum == 0):
                if nums[0] == 0:
                    return 2
                else:
                    return 1
            else:
                if nums[0] == sum:
                    return 1
                else:
                    return 0
        elif (sum == 0 and n == 0):
            return 1
        # ans = countSum(nums, n-1, sum, dp)
        if (nums[n-1] <= sum):
            dp[n][sum] = countSum(nums, n-1, sum -
                                  nums[n-1], dp) + countSum(nums, n-1, sum, dp)
            return dp[n][sum] % mod
        else:
            dp[n][sum] = countSum(nums, n-1, sum, dp)
            return dp[n][sum] % mod
    dp = [[-1 for _ in range(sum+1)] for _ in range(n+1)]
    return countSum(nums, n, sum, dp) % mod


nums = [2, 3, 5, 6, 8, 10]
n = 6
sum = 10

print(perfectSum(nums, n, sum))


""" 
Without Memoization
"""


# def perfectSum(nums, n, sum):
#     def countSum(nums, n, sum, dp):
#         if (n == 0) and (sum == 0):
#             return 0
#         elif (n == 1):
#             if (sum == 0):
#                 if nums[0] == 0:
#                     return 2
#                 else:
#                     return 1
#             else:
#                 if nums[0] == sum:
#                     return 1
#                 else:
#                     return 0
#         elif (sum == 0 and n == 0):
#             return 1
#         if (nums[n-1] <= sum):
#             return countSum(nums, n-1, sum-nums[n-1], dp) + countSum(nums, n-1, sum, dp)
#         else:
#             return countSum(nums, n-1, sum, dp)

#     return countSum(nums, n, sum, dp)


# nums = [2, 3, 5, 6, 8, 10]
# n = 6
# sum = 10
# # dp = [[-1 for _ in range(sum+1)] for _ in range(n+1)]

# print(perfectSum(nums, n, sum))
