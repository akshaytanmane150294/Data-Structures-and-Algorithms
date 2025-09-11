


def peakmountain(nums):
    n = len(nums)
    def solve(nums,left,right):
        if left == right:
            return left
        mid = (left+right)//2
        if nums[mid] > nums[mid+1]:
            return solve(nums,left,mid) 
        else:
            return solve(nums,mid+1,right)
    return solve(nums,0,n-1)

# print(peakmountain([0,10,5,2]))

###########################################
def peakMountain2(nums):
    n = len(nums)
    start = 1
    end = n-2
    
    while start<= end:
        mid = (start+end)//2
        if nums[mid-1] < nums[mid] > nums[mid+1]:
            return mid
        if nums[mid] > nums[mid-1]:
            start = mid+1
        else:
            end = mid-1
print(peakMountain2([0,10,5,2]))