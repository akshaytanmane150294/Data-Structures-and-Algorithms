

def gcd(a,b):
    while a > 0 and b > 0:
        if a > b:
            a = a % b
        else:
            b = b % a
            
    if a == 0 :
        return b 
    elif b == 0 :
        return a
print(gcd(24,36))