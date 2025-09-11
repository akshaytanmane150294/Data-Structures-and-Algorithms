

def paralledProcessing(n, arr):

    if n == 1:
        return arr[0]
    elif n == 2:
        return max(arr[0], arr[1])
    else:
        a1 = arr[0]
        a2 = arr[n-1]
        i = 1
        j = n-2
        while i <= j:
            if a1 <= a2:
                a1 += arr[i]
                i += 1
            else:
                a2 += arr[j]
                j -= 1
            res = max(a1, a2)
        return res


# 2nd Approach Binary search
def check(arr, n, k, mid):
    w = 1
    curr = 0
    for i in range(n):
        curr += arr[i]
        if curr > mid:
            w += 1
            curr = arr[i]
    return w <= k


def paralledProcessingBinarySearch(n, arr):
    n = len(arr)
    low = max(arr)
    high = sum(arr)
    ans = high
    while low <= high:
        mid = (low + high)//2
        if check(arr, n, 2, mid):
            ans = mid
            high = mid-1
        else:
            low = mid+1
    return ans


print(paralledProcessingBinarySearch(5, [1, 2, 3, 4, 5]))
