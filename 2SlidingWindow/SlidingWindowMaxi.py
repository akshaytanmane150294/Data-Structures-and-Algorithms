
import heapq

def slidingWindowmax(arr,k):
    n = len(arr)
    output = []
    queue = []
    i = 0
    j = 0
    maxCount = 0
    
    while j < n:
        # cal
        queue.append(arr[j])
        
        if j-i+1 <k:
            j+=1
        elif j - i +1 == k:
            maxCount = max(queue)
            output.append(maxCount)
            if arr[i] == queue[0]:
                queue.pop(0)
                  
            j += 1
            i += 1
    return output

print(slidingWindowmax([1,3,-1,-3,5,3,6,7],3))
            
            
            