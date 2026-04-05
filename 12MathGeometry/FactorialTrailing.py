


def factorialTrailing(n):
    fact = [1]*(n+1)
    for i in range(1, n+1):
        fact[i] = fact[i-1] * i
        
    newstring = str(fact[n])
    m = len(newstring)-1
    count = 0
    
    while m > 0 and newstring[m] == '0':
        count += 1
        m -= 1
    return count
print(factorialTrailing(20))