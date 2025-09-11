
def AllocateBook(arr,k):
    n = len(arr)
    start = max(arr)
    end = sum(arr)
    ans = -1
    def isValid(arr,k,mid):
        student = 1
        allocatepage = arr[0]
        for  i in range(1,len(arr)):
            if allocatepage + arr[i] <= mid:
                allocatepage = allocatepage + arr[i]
            else:
                allocatepage = arr[i]
                student += 1
                
        if student == k:
            return True
        else:
            return False
            
    while start <= end:
        mid = (start+ end)//2
        if isValid(arr,k,mid):
            ans = mid
            end = mid-1
        else:
            start = mid+1
    return ans

print(AllocateBook([22, 23, 67],1))