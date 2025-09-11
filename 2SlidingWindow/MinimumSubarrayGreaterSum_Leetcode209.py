
# Two Pointer's
def minSubArrayLen(nums, target):
    size = len(nums)
    map = 0
    i = 0
    j = 0
    minCount = size
    while j < size:
        map += nums[j]
        while map >= target:
            minCount = min(minCount, j-i+1)
            map -= nums[i]
            i += 1
        j += 1
    return 0 if minCount == 1000000000 else minCount


# nums = [2, 3, 1, 2, 4, 3]
# target = 7
target = 4
nums = [1, 4, 4]

# nums = [1, 2, 3, 4, 5]
# target = 11
# ouput = 3
print(minSubArrayLen(nums, target))
