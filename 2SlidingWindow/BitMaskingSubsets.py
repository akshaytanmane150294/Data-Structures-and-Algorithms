
def subsets(arr):
    n = len(arr)
    subscount = 1 << n
    subsets = []
    for mask in range(subscount):
        subset = []
        for i in range(n):
            if (mask & (1 << i) != 0):
                subset.append(arr[i])
        subsets.append(subset)
        
    return subsets
print(subsets([2,4,5]))