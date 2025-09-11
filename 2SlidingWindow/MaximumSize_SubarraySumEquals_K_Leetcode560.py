def subarraySum(nums, k):
    # size = len(nums)
    # currSum = 0
    # remainSum = 0
    # map = {}
    # map[0] = 1
    # result = 0
    # for num in nums:
    #     currSum += num
    #     remainSum = currSum-k

    #     if remainSum in map:
    #         result += map[remainSum]

    #     map[currSum] = map.get(currSum, 0)+1
    # return result
    size = len(nums)
    i = 0
    currSum = 0
    result = 0
    countZeros = 0

    for j in range(size):
        currSum += nums[j]
        while i < j and (nums[i] == 0 or currSum > k):

            if nums[i] == 0:
                countZeros += 1
            else:
                countZeros = 0
            currSum -= nums[i]
            i += 1

        if currSum == k:
            result += 1 + countZeros

    return result


nums = [1, 1, 1]
k = 2
print(subarraySum(nums, k))
