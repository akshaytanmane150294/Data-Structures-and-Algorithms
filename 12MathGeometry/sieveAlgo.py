


def sieveAlgo(n):
    isPrime = [True]*n
    isPrime[0] = isPrime[1] = False
    for i in range(2, n):
        if isPrime[i]:
            for j in range(i*2, n, i):
                isPrime[j] = False
                
    for i in range(30):
        print(i,isPrime[i])
        
sieveAlgo(30)