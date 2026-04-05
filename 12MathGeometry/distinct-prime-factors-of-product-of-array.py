
MaxN = 10**4
def HighestPrimeFact(x):
    highest = [0] * (MaxN+1)

    isPrime = [True] * (MaxN+1)
    isPrime[0] = isPrime[1] = False 

    for i in range(2, MaxN+1):
        if isPrime[i]:
            for j in range(i, MaxN+1, i):
                isPrime[j] = False
                highest[j] = i
    return highest[x]


def distinctPrimeFactors(nums) -> int:
    
    newset = set()
    highest = [0] * (MaxN+1)

    isPrime = [True] * (MaxN+1)
    isPrime[0] = isPrime[1] = False 

    for i in range(2, MaxN+1):
        if isPrime[i]:
            for j in range(i, MaxN+1, i):
                isPrime[j] = False
                highest[j] = i
    
    for i in nums:
        while i > 1:
            pf = highest[i]
            while i % pf == 0:
                i = i // pf
                newset.add(pf)
    return newset

print(distinctPrimeFactors([2,4,3,7,10,6]))
