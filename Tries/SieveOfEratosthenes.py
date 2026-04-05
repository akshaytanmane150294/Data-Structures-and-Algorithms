


def sieveofEratosthenes(N):
    count = 0
    isPrime = [True]*(N+1)
    for i in range(2, N):
        if isPrime[i]:
            count += 1
            j = i * 2
            while j < N:
                isPrime[j] = False
                j += i
    return count
print(sieveofEratosthenes(25))
                