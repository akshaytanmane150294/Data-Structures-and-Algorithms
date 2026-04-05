


def isPrimecheck(n):
    isprime = True
    for i in range(2,n):
        if n % i == 0:
            isprime = False
            break
    return isprime
# print(isPrimecheck(12))


def primeFact(n):
    output = []
    for i in range(2, n):
        while n % i == 0:
            output.append(i)
            n = n // i
    return output
print(primeFact(36))
    
