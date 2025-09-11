

def rotateFuntion(arr):
    n = len(arr)

    totalSum = sum(arr)
    currSum = sum(i*arr[i] for i in range(n))

    maxCount = currSum
    for k in range(1, n):
        currSum = currSum + totalSum - n * arr[-k]
        maxCount = max(maxCount, currSum)
    return maxCount


print(rotateFuntion([4, 3, 2, 6]))
