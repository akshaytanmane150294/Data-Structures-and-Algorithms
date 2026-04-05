

def shopCandymin(arr, n, k):
    arr.sort()
    i = 0
    j = n-1
    mincost = 0
    while i <= j:
        mincost += arr[i]
        j -= k
        i += 1
    
    arr.sort(reverse = True)
    i = 0
    j = n-1
    maxcost = 0
    while i <= j:
        maxcost += arr[i]
        j -= k
        i += 1
        
    return [mincost, maxcost]

# print(shopCandymin( [3, 2, 1, 4], 4, 2))



def shopCandywithDiscount(cost):
    cost.sort(reverse = True)
    n = len(cost)
    i = 0
    j = n - 1
    k = 2
    minCost = 0
    
    while i < j:
        minCost += cost[i]
        if k == i:
            minCost -= cost[i]
            k += i+1 
        i += 1
    return minCost
print(shopCandywithDiscount([6,5,7,9,2,2]))