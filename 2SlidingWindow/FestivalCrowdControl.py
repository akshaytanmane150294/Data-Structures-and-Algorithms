


def FestivalCrowdControl(arr,k):
    n = len(arr)
    i = 0
    j = 0
    lencount = 0
    maxCount = 0
    while j < n :
        
        lencount = j - i + 1
        
        if arr[j] == 0:
            k -= 1
            
        if k > 0:
            j+=1
            
        elif k == 0 :
            maxCount = max(maxCount, lencount)
            if arr[i] == 0:
                k += 1
                i += 1
            j += 1
    return maxCount

print(FestivalCrowdControl([1,1,0,1,1,0,1,0,1], 1))