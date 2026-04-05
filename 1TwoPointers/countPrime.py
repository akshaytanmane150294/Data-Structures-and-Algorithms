

def countPrimes(n) -> int:
    isPrime = [True]*n
    isPrime[0] = isPrime[1] = False
    count = 0
    for i in range(2, n):
        if isPrime[i]:
            for j in range(2*i, n, i):
                isPrime[j] = False
                
    for i in range(n):
        if isPrime[i]:
            count += 1
    return count
print(countPrimes(10))


# 0 1 2 3 4 5 6 7 8 9
# 1 2 3 4 5 6 7 8 9 10