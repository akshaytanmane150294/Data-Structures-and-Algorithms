


def histogramRect(nums):
    stk = []
    n = len(nums)
    #right smaller value
    right = [-1] * n
    for i in range(n-1,-1,-1):
        while len(stk) > 0 and nums[i] <= nums[stk[-1]]:
            stk.pop()
        if not stk: # empty hai 
            right[i] = n
        else:
            right[i] = nums[stk[-1]]
        stk.append(i)
        
    while stk:
        stk.pop()
        
    # left smaller value
    left = [-1] * n
    for i in range(n):
        while len(stk) > 0 and nums[i] <= nums[stk[-1]]:
            stk.pop()
        if not stk: # empty hai 
            left[i] = -1
        else:
            left[i] = nums[stk[-1]]
        stk.append(i)
    ans = 0
    for i in range(n):
        width = right[i] - left[i] -1
        area = nums[i] * width
        ans = max(area,ans)
    return ans
                    
print(histogramRect([2,1,5,6,2,3]))