def numSubarrayProductLessThanK(nums, k):
    size = len(nums)
    product = 1
    i = 0
    count = 0
    if k <= 1:
        return 0
    for j in range(size):
        product *= nums[j]
        while product >= k:
            product = int(product/nums[i])
            i += 1
        count += j-i+1

    return count


nums = [10, 5, 2, 6]
k = 100
# oupt = 18
print(numSubarrayProductLessThanK(nums, k))
