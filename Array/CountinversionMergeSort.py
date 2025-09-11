

def mergeSortCountInversion(nums):
    n = len(nums)
    
    def merge(nums,start,mid,end):
        i = start
        j = mid+1
        ans = []
        invCount = 0
        while i <= mid and j <= end:
            if nums[i] <= nums[j]:
                ans.append(nums[i])
                i += 1
            else: # nums[i] >= nums[j] ans i > j
                ans.append(nums[j])
                invCount += (mid-i+1)
                j += 1
        
        while i <= mid:
            ans.append(nums[i])
            i += 1
        while j <= end:
            ans.append(nums[j])
            j += 1
        for idx in range(len(ans)):
            nums[idx+start] = ans[idx]
        return invCount                
                
        
    def mergeSort(nums,start,end):
        if start < end:
            mid = (start+ end)//2
            left = mergeSort(nums,start,mid) ## left bhi invidual invcount count ho skta hai
            right = mergeSort(nums,mid+1,end) ## right bhi invidual invcount count ho skta hai
            
            invCountall = merge(nums,start,mid,end)
            
            return invCountall + left + right # islia teeno ko add kiye
        return 0
    return mergeSort(nums,0, n-1)
    

print(mergeSortCountInversion([5, 3, 2, 4, 1]))