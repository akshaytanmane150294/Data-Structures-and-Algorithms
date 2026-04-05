


def TaskSchedular(arr, n):
    hsh = {}
    count = 0
    for val in arr:
        hsh[val] = hsh.get(val, 0)+1
        count = max(count, hsh[val])
    
    ans = (count-1)*(n+1)
    
    for val in hsh:
        if hsh[val] == count:
            ans += 1
        
    return max(ans, len(arr))
print(TaskSchedular(["A","A","A","B","B","B"], 2))