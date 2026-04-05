
        
def search(arr, target):
    start = 0
    end = len(arr)-1
    while start <= end:
        mid = start+ (end-start)//2
        
        if arr[mid] ==  target:
            return True
        
        if arr[start] == arr[mid] and arr[mid] == arr[end]:
            start += 1
            end -= 1
            continue
            
        if arr[start] <= arr[mid]:
            if arr[start] <= target < arr[mid]:
                end = mid-1
            else:
                start = mid+1
                
        elif arr[mid] <= arr[end]:
            if arr[mid] < target <= arr[end]:
                start = mid+1
            else:
                end = mid-1
    return False    
print(search([1,0,1,1,1], 0))