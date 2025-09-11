def longestOnes(nums, k):
    size = len(nums)
    i = 0
    maxCount = 0
    count = 0
    for j in range(size):
        if nums[j] == 0:
            count += 1

        while count > k:
            if nums[i] == 0:
                count -= 1
            i += 1
        maxCount = max(maxCount, j-i+1)
    return maxCount


# nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0]
# k = 2
nums = [0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1]
k = 3
print(longestOnes(nums, k))
