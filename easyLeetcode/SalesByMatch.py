
def SalsbyMatch(nums):
    n = len(nums)
    newset = set()
    count = 0
    for i in range(n):
        if nums[i] in newset:
            newset.remove(nums[i])
            count += 1
        else:
            newset.add(nums[i])
    return count


nums = [10, 20, 20, 10, 10, 30, 50, 10, 20]
print(SalsbyMatch(nums))
