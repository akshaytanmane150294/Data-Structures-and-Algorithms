
import heapq
def frequencySort(arr):
    hsh = {}
    res = []
    maxHeap = []
    for i in range(len(arr)):
        hsh[arr[i]] = hsh.get(arr[i], 0)+1
    
    for key, val in hsh.items():
        heapq.heappush(maxHeap, (-val, key))
    
    while len(maxHeap) > 0:
        
        freq = -(maxHeap[0][0])
        val = maxHeap[0][1]
        for i in range(freq):
            res.append(val)
        heapq.heappop(maxHeap)
    return res

print(frequencySort([5, 5, 4, 6, 4]))



def frequencySort(arr):
    n = len(arr)
    arr.sort()
    i = 0
    freq = []
    while i < n:
        count = 1
        if i < n-1 and arr[i] == arr[i+1]:
            count += 1
            i += 1
        freq.append([count, arr[i]])
        i += 1
    freq.sort(key = lambda a: (-a[0], a[1]))
    
    ans = []
    for i in range(len(freq)):
        for j in range(freq[i][0]):
            ans.append(freq[i][1])
    return ans
    
    
    
    