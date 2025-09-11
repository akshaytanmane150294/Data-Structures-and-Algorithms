
def twoSumIPsorted(nums, k):
    n = len(nums)
    i = 0
    j = n-1
    while i < j:
        if nums[i] + nums[j] < k:
            i += 1
        elif nums[i] + nums[j] > k:
            j -= 1
        else:
            return [i+1, j+1]
    return []


nums = [1, 2, 4, 6, 8, 9]
k = 9
print(twoSumIPsorted(nums, k))
