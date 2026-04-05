



def longestallUniqueChar(arr):
    n = len(arr)
    i = 0
    j = 0
    map = {}
    maxCount = 0
    while j < n:
        map[arr[j]] = map.get(arr[j], 0)+1
        
        if len(map) == j-i+1:
            maxCount = max(maxCount, j-i+1)
            j+=1
        elif len(map) < j-i+1:
            while len(map) < j-i+1:
                map[arr[i]] -= 1
                if map[arr[i]] == 0:
                    del map[arr[i]]
                i += 1
            j += 1
    return maxCount
print(longestallUniqueChar("geeksforgeeks"))          