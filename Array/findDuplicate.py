def findDuplicate(nums):
    slow = nums[0]
    fast = nums[0]
    # cycle detect ke lia
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    # phir se start point se +1 ke speed se move hoga match point Repeat number
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow
        
print(findDuplicate([3,1,3,4,2]))