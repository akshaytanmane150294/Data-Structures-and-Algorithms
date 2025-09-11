

def xorQuriesaubarray(arr, queries):
    n = len(arr)
    prefix = [0]*n
    ans = []

    prefix[0] = arr[0]
    for i in range(1, n):
        prefix[i] = prefix[i-1] ^ arr[i]

    for left, right in queries:
        if left == 0:
            ans.append(prefix[right])
        else:
            ans.append(prefix[right] ^ prefix[left-1])
    return ans


arr = [1, 3, 4, 8]
queries = [[0, 1], [1, 2], [0, 3], [3, 3]]
print(xorQuriesaubarray(arr, queries))
