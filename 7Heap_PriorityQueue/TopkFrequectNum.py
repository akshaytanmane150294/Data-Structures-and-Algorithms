

import heapq
def topKelementFre(arr, k):
    n = len(arr)
    hsh = {}
    minHeap = []
    res = []
    for i in range(n):
        hsh[arr[i]] = hsh.get(arr[i], 0)+1
    
    for key, val in hsh.items():
        heapq.heappush(minHeap, (val, key))

        if len(minHeap) > k:
            heapq.heappop(minHeap)
            
    while len(minHeap) > 0:
        out = heapq.heappop(minHeap)
        res.append(out[1])
    return res
        
# print(topKelementFre([1,1,1,2,2,3],2))





#################
from collections import Counter
def topKelementFreMapsort(arr,k):
    n = len(arr)
    hsh = Counter(arr)
    
    freq = list(hsh.items())
    freq.sort(key=lambda x: (x[1], x[0]), reverse=True)
    
    res = []
    for i in range(k):
        res.append(freq[i][0])
    return res

print(topKelementFreMapsort([1,1,1,2,2,3],2))