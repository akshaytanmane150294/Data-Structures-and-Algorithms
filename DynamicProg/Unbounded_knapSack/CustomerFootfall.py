


def custFottball(arr,threasHold):
    n = len(arr)
    maxWindowsize = 0
    sumValue = 0
    i = 0
    j = 0
    
    while j < n:
        
        sumValue += arr[j]
        currlen = j-i+1
        averagevalue = sumValue//currlen
        
        if averagevalue > threasHold:
            sumValue -= arr[i]
            j += 1
            i += 1
        else:
            maxWindowsize = max(maxWindowsize, currlen)
            j += 1
            
    return maxWindowsize

print(custFottball([30,40,50,20,30,40,60],35))