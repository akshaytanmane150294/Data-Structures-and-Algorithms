
def stringtoInterger(strin):
    strin = strin.lstrip() 
    if not strin:
        return 0

    INT_min = -2**31
    INT_max = 2**31 - 1
    
    # + and - sign ke lia
    sign = 1
    i = 0
    if strin[i] == '-':
        sign = -1
        i += 1
    elif strin[i] == '+':
        sign = 1
        i += 1
    
    res = 0
    while i < len(strin) and strin[i].isdigit():
        digit = int(strin[i])
        # overflow check
        if res > (INT_max - digit)//10:
            return INT_max if sign == 1 else INT_min
        
        res = res*10 + digit
        i += 1
    return sign * res
    
print(stringtoInterger('-91283472332'))