
import heapq

def topKfrequentElement(arr,k):
    hsh = {}
    ans = []
    for i in arr:
        hsh[i] = hsh.get(i,0)+1
        
    maxHeap = []
    
    for key,val in hsh.items():
        heapq.heappush(maxHeap,(-val,key))
        
    count = 0
    while len(hsh) >= 0 and k > count:
        ele = heapq.heappop(maxHeap)
        ans.append(ele[1])
        k -= 1
    return ans

# print(topKfrequentElement([1,2,1,2,1,2,3,1,3,2],2))
print(topKfrequentElement([4,1,-1,2,-1,2,3],2))

