
def maximumTwinSumOptimized(arr, m):
    if len(arr) < m:
        return 0
    global_max = 0

    for i in range(len(arr)-m+1):
        minmizeDiff = arr[i+m-1] - arr[i]
        global_max = max(global_max, minmizeDiff)
    return global_max


arr = [2, 3, 5, 9]
m = 3
print(maximumTwinSumOptimized(arr, m))
