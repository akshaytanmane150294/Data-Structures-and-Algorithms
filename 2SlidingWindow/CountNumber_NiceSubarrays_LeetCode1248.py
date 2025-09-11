def CountNumberNiceSubarrays(nums, k):
    size = len(nums)
    prevCount = 0
    count = 0
    i = 0
    result = 0
    for j in range(size):
        if nums[j] % 2 != 0:
            count += 1
            prevCount = 0

        while count == k:
            prevCount += 1
            if nums[i] % 2 == 1:
                count -= 1
            i += 1
        result += prevCount

    return result


# nums = [1, 1, 2, 1, 1]
# k = 3
nums = [2, 2, 2, 1, 2, 2, 1, 2, 2, 2]
k = 2
print(CountNumberNiceSubarrays(nums, k))
