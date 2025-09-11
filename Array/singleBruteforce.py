

# Brute force 
def singleElementbrute(nums):
    n = len(nums)
    start = 0
    end = n-1
    if n == 1:
        return nums[0]
    
    while start <= end:
        mid = (start + end)//2
        if mid == 0 and nums[0] != nums[1]:
            return nums[mid]
        
        if mid == n-1 and nums[n-1] != nums[n-2]:
            return nums[n-1]
            
        if nums[mid-1] != nums[mid] and nums[mid] != nums[mid+1]:
            return nums[mid]
        if mid %2 == 0:
            if nums[mid-1] == nums[mid]:
                end = mid-1 
            else:
                start = mid+1
        else:
            if nums[mid] == nums[mid+1]:
                end = mid - 1 
            else:
                start = mid + 1
print(singleElementbrute([1,1,2,3,3,4,4,8,8]))
    