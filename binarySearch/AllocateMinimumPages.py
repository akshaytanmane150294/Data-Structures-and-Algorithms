

def allocationBook(nums,m):
    n = len(nums)
    start = 0
    end = sum(nums)
    ans = -1
    if n < m:
        return -1
    def isValid(nums,mid,m):   
        std = 1
        pages = 0
        for i in range(len(nums)):
            if nums[i] > mid:
                return False
            if pages + nums[i] <= mid:
                pages += nums[i]
            else:
                std += 1
                pages = nums[i]
    
        if std > m:
            return False
        else:
            return True
        
    while start <= end:
        mid = (start+ end)//2
        if isValid(nums,mid,m):
            ans = mid
            end = mid-1
        else:
            start = mid+1
    return ans

print(allocationBook( [15,17,20], 2))