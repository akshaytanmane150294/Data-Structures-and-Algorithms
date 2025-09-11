
def canJump(nums):
    n = len(nums)
    smallest = 0
    far, end = 0, 0
    for i in range(n-1):
        far = max(far, i+nums[i])
        if i == end:
            smallest += 1
            end = far
    return smallest


nums = [2, 3, 1, 1, 4]
print(canJump(nums))
