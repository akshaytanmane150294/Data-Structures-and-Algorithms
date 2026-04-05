

from math import gcd

MaxN = 10**5

def multiFindnumSieveNum(p, q, arr):
    
    arrcount = [0] * (MaxN+1)
    for i in arr:
        arrcount[i] += 1
        
    multiple = [0] * (MaxN+1)
    for i in range(1, MaxN+1):
        for j in range(i, MaxN+1, i):
            multiple[i] +=  arrcount[j]
            
    Lcm = p * q // gcd(p,q)
    ans = multiple[p] + multiple[q]
    if Lcm < MaxN:
        ans -= multiple[Lcm]
    return ans

print(multiFindnumSieveNum(4, 5 ,[2,3,4,9,6,5,20]))