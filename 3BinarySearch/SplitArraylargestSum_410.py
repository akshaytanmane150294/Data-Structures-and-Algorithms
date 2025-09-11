def splitArray(nums, k):
    n = len(nums)
    left = max(nums)
    allSum = 0
    for i in nums:
        allSum += i
    right = allSum
    result = 0

    def isvalid(nums, n, k, mid):
        if n < k:
            return -1
        sum = 0
        subarray = 1
        for i in range(n):
            sum += nums[i]
            if sum > mid:
                subarray += 1
                sum = nums[i]
        return subarray <= k

    while left <= right:
        mid = left + (right-left)//2
        if isvalid(nums, n, k, mid) == True:
            result = mid
            right = mid-1
        else:
            left = mid+1
    return result


# nums = [7, 2, 5, 10, 8]
# k = 2
# nums = [1, 2, 3, 4, 5]
# k = 2
nums = [1, 4, 4]
k = 3
print(splitArray(nums, k))
