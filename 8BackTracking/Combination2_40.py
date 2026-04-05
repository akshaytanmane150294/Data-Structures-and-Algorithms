
def solve(nums, i, temp, result, target):
    if target < 0:
        return

    if target == 0:
        result.append(list(temp))
        return
    
    for idx in range(i, len(nums)):
        if idx > i and nums[idx] == nums[idx-1]: #Dupicate ager same level me
            continue
        temp.append(nums[idx])
        solve(nums, idx+1, temp, result, target-nums[idx])
        temp.pop()
    return


def combinationSum2(nums, target):
    temp = []
    result = []
    nums.sort()
    solve(nums, 0, temp, result, target)
    return result


nums = [10, 1, 2, 7, 6, 1, 5]
target = 8
print(combinationSum2(nums, target))
