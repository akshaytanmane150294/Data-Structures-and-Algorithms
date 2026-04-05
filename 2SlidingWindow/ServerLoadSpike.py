

from collections import deque
def serverLoadspike(arr, k):
    n = len(arr)
    i = 0
    j = 0
    
    que = deque()
    output = []
    
    while j < n:
        if not que:
            que.append(arr[j])
        else:
            while len(que) != 0 and arr[j] > que[-1]:
                que.pop()
            que.append(arr[j])
        
        if j - i + 1 < k:
            j += 1
        elif j - i+ 1 == k:
            val = que[0]
            output.append(val)
            if arr[i] == que[0]:
                que.popleft()
                
            i += 1
            j += 1    
    return output
print(serverLoadspike([5,3,8,9,2,10,6], 2)) 