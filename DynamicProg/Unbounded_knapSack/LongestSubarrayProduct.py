


def longestSubarrayProduct(arr, magiclimit):
    
    n = len(arr)
    
    i = 0
    j = 0
    
    productvalue = 1
    maxCount = 0
    
    while j < n:
        productvalue *= arr[j]
        lencount = j-i+1
        
        if productvalue <= magiclimit:
            maxCount = max(maxCount, lencount)
            j += 1
        else:
            productvalue //= arr[i]
            i += 1
            j += 1
    return maxCount
print(longestSubarrayProduct([2,1,3,2,4], 12))
        
            