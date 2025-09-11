def allocateMinPages(nums, k):
    n = len(nums)
    left = nums[n-1]
    allsum = 0
    for i in nums:
        allsum += i
    right = allsum

    result = -1

    def is_valid(nums, n, k, mid):
        student = 1
        sum = 0
        if n < k:
            return -1

        for i in range(n):
            sum += nums[i]
            if sum > mid:
                student += 1
                sum = nums[i]
            if student > k:
                return False
        return True

    while left <= right:
        mid = left + (right-left)//2
        if is_valid(nums, n, k, mid) == True:
            result = mid
            right = mid-1
        else:
            left = mid+1
    return result


# nums = [12, 34, 67, 90]
nums = [1, 4, 8, 10, 20]
k = 3
print(allocateMinPages(nums, k))
