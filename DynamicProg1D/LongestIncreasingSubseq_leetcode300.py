
def lengthOfLIS(nums):
    n = len(nums)
    dp = [[-1] * (n + 1) for _ in range(n)]
    return solve(0, -1, nums, n, dp)


def solve(index, prevInd, nums, n, dp):
    if index == n:
        return 0

    if dp[index][prevInd + 1] != -1:
        return dp[index][prevInd + 1]

    length = 0 + solve(index + 1, prevInd, nums, n, dp)

    if prevInd == -1 or nums[index] > nums[prevInd]:
        length = max(length, 1 + solve(index + 1, index, nums, n, dp))

    dp[index][prevInd + 1] = length
    return length


nums = [10, 9, 2, 5, 3, 7, 101, 18]
print(lengthOfLIS(nums))

# def lengthOfLIS(nums):
#     n = len(nums)
#     prev = -1
#     i = 0

#     def solve(i, prev, nums, dp):
#         if (i == n):
#             return 0
#         if (prev != -1 and dp[i][prev] != -1):
#             return dp[i][prev]
#         take = 0
#         if (prev == -1 or nums[i] > nums[prev]):
#             take = 1+solve(i+1, i, nums, dp)

#         skip = solve(i+1, prev, nums, dp)

#         if (prev != -1):
#             dp[i][prev] = max(take, skip)
#         return max(take, skip)

#     # dp = [[0 for _ in range(2501)] for _ in range(2501)]
#     dp = [[-1] * (n + 1) for _ in range(n + 1)]
#     return solve(i, prev, nums, dp)


# nums = [10, 9, 2, 5, 3, 7, 101, 18]
# print(lengthOfLIS(nums))
