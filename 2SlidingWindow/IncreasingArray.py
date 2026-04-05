
# Prefix maximum
def increasingArray(n,arr):
    prev = arr[0]
    moves = 0
    for i in range(n):
        if arr[i] >= prev:
            prev = arr[i]
        elif arr[i] < prev:
            moves += prev - arr[i]
    return moves

print(increasingArray(5, [3, 2 ,5 ,1 ,7]))
