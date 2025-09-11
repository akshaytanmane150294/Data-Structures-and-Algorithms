

def removeElement(arr, k):
    n = len(arr)
    minval = min(arr)
    maxval = max(arr)
    if n == 1 or minval+maxval <= k:
        return "YES"
    else:
        return "NO"


# arr = [1]
arr = [1, 4, 3, 5]
k = 7
print(removeElement(arr, k))
