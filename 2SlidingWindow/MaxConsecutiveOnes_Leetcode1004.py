
def longestOnes( nums, k) -> int:
    n = len(nums)
    maxCount = 0
    stk = []
    i = 0
    j = 0
    fixedvalue = k
    while j < n:
        if nums[j] == 0:
            fixedvalue -= 1
        
        if fixedvalue == 0:
            maxCount = max(maxCount, j-i+1)
            i += 1
            j += 1
            fixedvalue = k
        else:
            j += 1
    return maxCount
print(longestOnes([1,1,1,0,0,0,1,1,1,1,0], 2))
        
