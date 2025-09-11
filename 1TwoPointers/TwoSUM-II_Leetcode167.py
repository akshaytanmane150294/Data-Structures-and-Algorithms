def twoSum(nums, k):
    size = len(nums)
    i = 0
    sum = 0
    for j in range(size-1, -1, -1):
        sum = nums[i]+nums[j]
        if sum < k:
            i += 1
        elif sum == k:
            return [i+1, j+1]
    return [i+1, j+1]


nums = [2, 7, 11, 15]
k = 9
# nums = [2, 3, 4]
# k = 6

print(twoSum(nums, k))
