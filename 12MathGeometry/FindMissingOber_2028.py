

def findMissingObers(arr, mean, n):
    count = 0
    m = len(arr)
    for i in arr:
        count += i
    currSum = count
    totalSum = mean*(m+n)
    missingSum = totalSum - currSum

    if missingSum < n or missingSum > 6*n:
        return []

    ans = [1]*n
    missingSum -= n
    for i in range(n):
        if missingSum > 0:
            add = min(5, missingSum)
            ans[i] += add
            missingSum -= add
        else:
            break
    return ans


arr = [1, 2, 3, 4]
mean = 6
n = 4
print(findMissingObers(arr, mean, n))
