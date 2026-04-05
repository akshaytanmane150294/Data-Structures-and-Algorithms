
from collections import deque

def maxSubarray(arr, k):
    n = len(arr)
    que = deque()
    output = []
    i = 0
    j = 0
    while j < n:
        if not que:
            que.append(arr[j])
        else:
            # queue ke last element ko check kr   
            while len(que) != 0 and arr[j] > que[-1]:
                # or que ke piche hta rha
                que.pop()
            que.append(arr[j])
             
        if j - i + 1 < k:
            j += 1
        elif j - i + 1 == k:
            val = que[0]
            output.append(val)
            if arr[i] == que[0]:
                que.popleft()
                
            i += 1
            j += 1
    return output   
            
        
print(maxSubarray([1,3,-1,-3,5,3,6,7], 3))