N = 10
def sumOfDivisor():
    divSum = [0]*(N+1)
    for i in range(1,N+1):
        for j in range(i,N+1,i):
            divSum[j] += i
    return divSum
print(sumOfDivisor())