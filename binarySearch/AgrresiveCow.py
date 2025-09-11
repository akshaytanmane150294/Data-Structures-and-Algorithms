


def aggresiveCow(nums,c):
    start = 1
    end = max(nums) - min(nums)
    nums.sort()
    ans = -1
    def isPossible(nums,mid,c):
        cow = 1 
        possibleshell = nums[0]
        for i in range(len(nums)):
            if nums[i] - possibleshell >= mid:
                cow += 1
                possibleshell = nums[i]
            if cow == c:
                return True
        return False
        
    while start <= end:
        mid = (start+end)//2
        if isPossible(nums,mid,c):
            ans = mid
            start = mid+1
        else:
            end = mid-1
    return ans
print(aggresiveCow([1,2,8,4,9],3))