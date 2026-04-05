from collections import deque
def reverseFirstKelement(que,k):
    if len(que) < k:
        return que
            
    queue = deque(que)
    arr = []
    
    for _ in range(k):
        val = queue.popleft()
        arr.append(val)
        
    arr.reverse()
    for _ in range(k):
        val = arr.pop()
        queue.appendleft(val)
        
    result = []
    for _ in range(len(queue)):
        val = queue.popleft()
        result.append(val)
        
    return result

print(reverseFirstKelement([1,2,3,4,5],3))
