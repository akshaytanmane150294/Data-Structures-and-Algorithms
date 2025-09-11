
def search(nums,target) -> int:
    n = len(nums)
    def solve(nums,left,right,target):
        if left > right:
            return -1
        mid = (left+right)//2
        
        if nums[mid] == target:
            return mid
        
        if nums[left] <= nums[mid]:
            if nums[left] <= target <= nums[mid]:
                return solve(nums,left,mid-1,target)
            else:
                return solve(nums,mid+1,right, target)   
        else:
            if  nums[mid] <= target <=  nums[right]:
                return solve(nums,mid+1,right, target)
                
            else :
                return solve(nums,left,mid-1,target)
    return solve(nums,0,n-1,target)

print(search([4,5,6,7,0,1,2],0))