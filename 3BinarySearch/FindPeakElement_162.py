def findPeakElement(nums):
    n = len(nums)
    left = 0
    right = n-1

    while left < right:
        mid = left + (right-left)//2
        if nums[mid] < nums[mid+1]:
            left = mid + 1
        else:
            right = mid
    return right


nums = [1, 2, 3, 1]
# nums = [1, 2]
print(findPeakElement(nums))
