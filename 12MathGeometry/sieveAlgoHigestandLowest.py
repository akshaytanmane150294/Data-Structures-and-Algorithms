


def sieveAlgoHighestLowest(N):
    isprime = [True]*(N)
    isprime[0] = isprime[1] = False
    lowp = [0]*(N)
    highp = [0]*(N)
    
    for i in range(2, N):
        if isprime[i]:
            lowp[i] = highp[i] = i
            for j in range(i, N, i):
                isprime[j] = False
                
                highp[j] = i
                
                if lowp[j] == 0:
                    lowp[j] = i
                    
    for i in range(1,30):
        print(i,lowp[i],highp[i])
        
    res = []
    num = 24
    while num > 1:
        primeFact = highp[num]
        while num % primeFact == 0:
            num = num // primeFact
            res.append(primeFact)
    return res
print(sieveAlgoHighestLowest(30))
