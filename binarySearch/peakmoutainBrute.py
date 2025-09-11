def peakMoutainbruteforce(nums):
    n = len(nums)
    start = 1
    end = n-2
    while start <= end:
        mid = (start+end)//2
        if nums[mid-1] < nums[mid] and nums[mid] > nums[mid+1]:
            return mid
        
        if nums[mid-1] <= nums[mid]:
            start = mid+1
        else:
            end = mid-1
print(peakMoutainbruteforce([3,4,5,1]))