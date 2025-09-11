def SearchRange(nums, target):
    n = len(nums)

    def findLeftMost(nums, target, n):
        left = 0
        right = n-1
        left_most = -1
        while left <= right:
            mid = left + (right-left)//2
            if nums[mid] == target:
                left_most = mid
                right = mid-1
            elif nums[mid] < target:
                left = mid+1
            else:
                right = mid-1
        return left_most

    def findRightMost(nums, target, n):
        n = len(nums)
        left = 0
        right = n-1
        right_most = -1
        while left <= right:
            mid = left + (right-left)//2
            if nums[mid] == target:
                right_most = mid
                left = mid+1
            elif nums[mid] < target:
                left = mid+1
            else:
                right = mid-1
        return right_most

    left_most = findLeftMost(nums, target, n)
    right_most = findRightMost(nums, target, n)

    return [left_most, right_most]


nums = [5, 7, 7, 8, 8, 10]
target = 8
print(SearchRange(nums, target))
