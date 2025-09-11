
def longestMountain(arr):
    n = len(arr)
    if n < 3:
        return 0
    maxSubarrLen = 0
    for i in range(1, n-1):
        if arr[i-1] < arr[i] > arr[i+1]:
            # Left expansion
            left = i-1
            while left > 0 and arr[left] > arr[left-1]:
                left -= 1
            # Right expansion
            right = i+1
            while right < n-1 and arr[right] > arr[right+1]:
                right += 1
            maxSubarrLen = max(maxSubarrLen, right-left+1)
    return maxSubarrLen


arr = [2, 1, 4, 7, 3, 2, 5]
print(longestMountain(arr))
