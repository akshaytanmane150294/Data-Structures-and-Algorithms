



def sieveof(n):
    count = 0
    isprime = [True]*(n+1)
    isprime[0] = isprime[1] = False
    for i in range(2, n):
        if isprime[i]:
            count += 1
            j = i*2
            while j < n:
                isprime[j] = False
                j += i
    return count 
print(sieveof(20))