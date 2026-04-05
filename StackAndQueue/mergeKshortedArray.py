
import heapq

def mergekShortedArray(arrays):
    minheap = []
    result = []
    for i in range(len(arrays)):
        if arrays[i]:
            heapq.heappush(minheap,(arrays[i][0],i,0))
    
    while minheap:
        val,row,col = heapq.heappop(minheap)
        result.append(val)    

        if col + 1 < len(arrays[row]):
            nextval = arrays[row][col + 1]
            heapq.heappush(minheap,(nextval,row,col+1))
    return result

print(mergekShortedArray([
    [1, 4, 5],
    [1, 3, 4],
    [2, 6]
]))