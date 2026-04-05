
import heapq
def firstOccurance(string):
    hsh = {}
    indexmap = {}
    heap = []
    for idx, char in enumerate(string):
        hsh[char] = hsh.get(char, 0)+1

        if char not in indexmap:
            indexmap[char] = idx
    
    for char in hsh:
        if hsh[char] == 1:
            heapq.heappush(heap,(indexmap[char],char))
    
    if heap:
        return heap[0][0]
    else:
        return -1
            
    
print(firstOccurance("loveleetcode"))