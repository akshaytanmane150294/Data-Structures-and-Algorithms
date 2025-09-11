def numSubarraysWithSum(nums, goal):
    size = len(nums)
    currSum = 0
    result = 0
    map = {}
    map[0] = 1
    for num in nums:
        currSum += num
        remainSum = currSum - goal
        if remainSum in map:
            result += map[remainSum]

        map[currSum] = map.get(currSum, 0)+1

    return result


nums = [1, 0, 1, 0, 1]
goal = 2
print(numSubarraysWithSum(nums, goal))
