def majorityElement(nums) :
    ans1 = ans2 = None
    freq1 = freq2 = 0
    
    for val in nums:
        if freq1 == 0:
            ans1 = val
            freq1 = 1
        elif freq2 == 0:
            ans2 = val
            freq2 = 1
        elif val == ans1:
            freq1 += 1
        elif val == ans2:
            freq2 += 1
        else:
            freq1 -= 1
            freq2 -= 1
    
    res = []
    
    if nums.count(ans1) > len(nums)//3:
        res.append(ans1)
    
    if ans1 != ans2 and nums.count(ans2) > len(nums)//3: # for exa. [0,0,0] ke ans1 != ans2
        res.append(ans2)
    return res
            

print(majorityElement([0,0,0]))