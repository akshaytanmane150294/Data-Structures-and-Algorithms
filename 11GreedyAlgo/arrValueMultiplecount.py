


def arrValueMultiplecount(arr):
    maxVal = max(arr)
    n = len(arr)
    
    # freq har element ka    
    freq = [0]*(maxVal+1)
    for x in arr:
        freq[x] += 1
    
    count = [0]*(maxVal+1)
    for i in range(1, maxVal+1):
        for j in range(i, maxVal+1, i):
            count[i] += freq[j]
    print(count)
# print(arrValueMultiplecount([2, 3, 4, 6, 8, 9]))



def sumOfDivisor(N):
    divSum = [0]*(N+1)
    for i in range(1, N+1):
        for j in range(i, N+1, i):
            divSum[i] += 1
    return divSum
print(sumOfDivisor(10))