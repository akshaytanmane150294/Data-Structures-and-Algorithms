def maxScore(arr, k):
    n = len(arr)
    window = arr[n-k:]

    window_sum = sum(arr[n-k:])  # arr[4:]
    total = window_sum
    left = 0

    for right in range(n-k, n):
        window_sum = window_sum - arr[left]-arr[right]
        total = max(total, window_sum)
        left += 1
    return total


cardPoints = [1, 2, 3, 4, 5, 6, 1]
k = 3
print(maxScore(cardPoints, k))
