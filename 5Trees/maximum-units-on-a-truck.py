


from collections import deque
def maxUnitTruck(boxtypes, n):
    boxtypes.sort(key=lambda x:x[1], reverse=True)
    currSum = 0
    maxSum = 0
    val = 0
    while boxtypes:
        boxcount, freq = boxtypes.pop(0)
        val = val + boxcount
        if val < n:
            currSum += boxcount * freq 
        else:
            diff =  n - val + boxcount 
            while diff > 0:
                currSum += 1*freq
                diff -= 1
            break    
    maxSum = max(maxSum, currSum) 
    return maxSum
print(maxUnitTruck([[5,10],[2,5],[4,7],[3,9]],10))