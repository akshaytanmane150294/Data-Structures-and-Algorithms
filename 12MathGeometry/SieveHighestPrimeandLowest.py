
MaxN = 10**5
def primeHighestSieve():
    higestPrime = [0]*(MaxN+1)
    #lowPrime = [0]*(MaxN+1)
    
    isPrime = [True]*(MaxN+1)
    isPrime[0] = isPrime[1] = False
    for i in range(2, MaxN+1):
        if isPrime[i]:
            for j in range(i, MaxN+1, i):
                isPrime[j] = False
                # highest Prime fact
                higestPrime[j] = i
                
                # lowest Prime fact
                
                # if lowPrime[j] == 0:
                #     lowPrime[j] = i
    return higestPrime

def distinctPrimeFact(x):
    ans = []
    while x > 1:
        primefact = primeHighestSieve()
        pf = primefact[x]
        while x % pf == 0:
            x = x//pf
        ans.append(pf)
    return ans

def canRemoveCons(arr, n):
    hsh = [0]*(MaxN+1)
    canRemove = [0]*(MaxN+1)
    
    for i in arr:
        hsh[i] = 1

    for i in range(2, MaxN+1):
        if hsh[i]:
            for j in range(i, MaxN+1, i*i):
                canRemove[j] = 1
    
    ans = distinctPrimeFact(n)
    ispossible = False
    
    for i in range(len(ans)):
        for j in range(i, len(ans)):
            product = ans[i]*ans[j]
            if i == j and n % product != 0:
                continue
            toremove = n // product
            if canRemove[toremove] == 1 or toremove == 1:
                ispossible = True
                break
        if ispossible:
            break
    return True if ispossible else False
print(canRemoveCons([2,22,7,10], 42))          
                
                
