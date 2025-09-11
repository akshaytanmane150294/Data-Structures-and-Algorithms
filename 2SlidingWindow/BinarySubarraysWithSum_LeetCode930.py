def numSubarraysWithSum(nums, goal):
    size = len(nums)
    i = 0
    currSum = 0
    result = 0
    countZeros = 0

    for j in range(size):
        currSum += nums[j]
        while i < j and (nums[i] == 0 or currSum > goal):

            if nums[i] == 0:
                countZeros += 1
            else:
                countZeros = 0
            currSum -= nums[i]
            i += 1

        if currSum == goal:
            result += 1 + countZeros

    return result


nums = [1, 0, 1, 0, 1]
goal = 2
# output = 4
print(numSubarraysWithSum(nums, goal))
