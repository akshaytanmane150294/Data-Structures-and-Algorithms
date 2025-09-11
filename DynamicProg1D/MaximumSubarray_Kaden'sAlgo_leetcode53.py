# " Kadane's Algorithm "
def maxSubArray(nums):
    n = len(nums)
    maxSum = nums[0]
    currSum = 0
    for i in nums:
        if currSum < 0:
            currSum = 0
        currSum += i
        maxSum = max(maxSum, currSum)
    return maxSum


nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print(maxSubArray(nums))


# def maxSubArray(nums):
#     n = len(nums)
#     maxSum = nums[0]
#     for i in range(n):
#         currSum = 0
#         for j in range(i, n):
#             currSum += nums[j]
#             maxSum = max(currSum, maxSum)
#     return maxSum


# nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# print(maxSubArray(nums))
