def minOperations(arr) -> int:
    n = len(arr)
    count = 0
    for i in range(n-2):
        if arr[i] == 0:
            arr[i] ^= 1
            arr[i+1] ^= 1
            arr[i+2] ^= 1
            count += 1
    return -1 if 0 in arr else count 
print(minOperations([0,1,1,1,0,0]))