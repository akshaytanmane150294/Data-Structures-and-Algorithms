def MaximumSubSubarraySize_K(nums, k):
    n = len(nums)
    i = 0
    j = 0
    currSum = 0
    maxSum = 0
    while j < n:
        currSum = currSum + nums[j]
        if j-i+1 < k:
            j += 1
        elif j-i+1 == k:
            maxSum = max(maxSum, currSum)
            currSum = currSum - nums[i]
            i += 1
            j += 1
    return maxSum


nums = [2, 5, 1, 8, 2, 9, 1]
k = 3
print(MaximumSubSubarraySize_K(nums, k))
