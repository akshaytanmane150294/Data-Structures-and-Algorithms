def search(nums, target):
    n = len(nums)
    left = 0
    right = n-1

    if target not in nums:
        return -1

    def findPivot(nums, left, right):
        while left < right:
            mid = left + (right-left)//2
            if nums[mid] > nums[right]:
                left = mid+1
            else:
                right = mid
        return right

    minIndex = findPivot(nums, left, right)

    def BinarySearch(left, right, nums, target):
        idx = -1
        while left <= right:
            mid = left + (right-left)//2
            if nums[mid] == target:
                idx = mid
                return idx
            elif nums[mid] < target:
                left = mid+1
            else:
                right = mid-1
        return idx

    idx = BinarySearch(left, minIndex-1, nums, target)
    if idx != -1:
        return idx

    idx = BinarySearch(minIndex, right, nums, target)
    return idx


# nums = [1]
# target = 1
# nums = [4, 5, 6, 7, 0, 1, 2]
# target = 0
nums = [1, 3]
target = 3
print(search(nums, target))
