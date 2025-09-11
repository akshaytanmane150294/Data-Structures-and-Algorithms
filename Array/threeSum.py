


def threeSum(nums):
    n = len(nums)
    hsh = []
    for i in range(n):
        for j in range(i+1,n):
            for k in range(j+1,n):
                if nums[i] + nums[j] + nums[k] == 0:
                    newSortedvalue = sorted([nums[i],nums[j], nums[k]])
                    if newSortedvalue not in hsh:
                        hsh.append(newSortedvalue)
    return hsh
            
# print(threeSum([-1,0,1,2,-1,-4]))

def threeSumhasing(nums):
    n = len(nums)
    nums.sort()
    uniquetrip = set()
    for i in range(n):
        target = -(nums[i])  # b + c = -a islia a+b+c = 0
        hsh = set()
        for j in range(i+1,n):
            third = target - nums[j]
            if third in hsh:
                trip = [nums[i],nums[j],third]
                uniquetrip.add(tuple(sorted(trip)))
            hsh.add(nums[j])
                    
    return [list(t) for t in uniquetrip]
        
# print(threeSumhasing([-1,0,1,2,-1,-4]))

def threeSumhasingTwoPOinter(nums):
    n = len(nums)
    nums.sort()
    ans = []
    for i in range(n):
        if i > 0 and nums[i] == nums[i-1]:
            continue
        
        j = i+1 
        k = n-1
        while j < k:
            sum = nums[i]+ nums[j]+ nums[k]
            if sum < 0:
                j+=1
            elif sum > 0 :
                k-=1
            else:
                ans.append([nums[i],nums[j],nums[k]])
                j += 1
                k -= 1
                while j < k and nums[j] == nums[j-1]:
                    j += 1
                
    return ans
            
print(threeSumhasingTwoPOinter([-1,0,1,2,-1,-4]))
            
        
            
        