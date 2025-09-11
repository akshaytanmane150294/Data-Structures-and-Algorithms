def minSubArrayLen(nums, k):
    i = 0
    j = 0
    minCount = 1000000000
    sum = 0
    size = len(nums)
    while j < size:
        sum += nums[j]
        if sum >= k:
            minCount = min(minCount, j-i+1)
            sum -= nums[i]
            i += 1
        j += 1
    return minCount


nums = [1, 4, 2, 2, 1, 4]
k = 5
print(minSubArrayLen(nums, k))
