
def reversePairs(nums):
    n = len(nums)
    def mergeSort(nums,start,mid,end):
        count = 0
        right = mid+1
        
        for i in range(start, mid+1):
            while right <= end and nums[i] > 2 * nums[right]:
                right += 1
            count = count + (right-(mid+1))

        i  = start 
        j = mid+1
        ans = []
        while i <= mid and j <= end:
            if nums[i] <= nums[j]:
                ans.append(nums[i])
                i += 1
            else:
                ans.append(nums[j])
                j += 1
        
        while i <= mid:
            ans.append(nums[i])
            i += 1
        while j <= end:
            ans.append(nums[j])
            j += 1
        
        for idx in range(len(ans)):
            nums[idx+start] = ans[idx]
        return count
        
    
    def solve(nums,start,end):
        if start < end:
            mid = (start + end)//2
            leftside = solve(nums, start, mid)
            rightside = solve(nums, mid+1, end)
            countboth = mergeSort(nums, start, mid, end)
            return leftside + rightside + countboth
        return 0
    return solve(nums, 0, n-1)