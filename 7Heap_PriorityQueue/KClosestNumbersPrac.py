

import heapq
def kClosestNumberprac(arr, k):
    n = len(arr)
    maxHeap = []
    res = []
    for i in range(n):
        heapq.heappush(maxHeap, (-(arr[i][0]*arr[i][0]+arr[i][1]*arr[i][1]), (arr[i][0],arr[i][1])))
        if len(maxHeap) > k:
            heapq.heappop(maxHeap)
        
    while len(maxHeap) > 0:
        val = heapq.heappop(maxHeap)
        res.append(list(val[1]))
    return res
# print(kClosestNumberprac([[1, 3], [-2, 2], [5, 8], [0, 1]],2))
        

def squareddis(point):
    return point[0]*point[0] + point[1]*point[1]

def cmp(p1, p2):
    return squareddis(p1) - squareddis(p2)

def kClosestNumberpracusingsort(points, k):
    
    points.sort(key=lambda x:squareddis(x))
    return points[:k]
print(kClosestNumberpracusingsort([[1, 3], [-2, 2], [5, 8], [0, 1]], 2))