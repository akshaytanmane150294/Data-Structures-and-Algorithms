


def BinaryNumberUsingand(n):
    if n == 0:
        return "0"
    binary = ''
    while n > 0:
        bit = n & 1
        binary = binary+str(bit)
        n = n >> 1
    return binary

def setcheck():
    i = 3
    a = 9 # 1001
    # set bit krna 
    
    # print(a | ( 1 << 1 ))
    
    print(a& (~(1<<3)))
    
    if (a & (1 << i)) != 0: # 1 << i ye 3 Zero add krr rha hai last me usko left shift bolte hai
        return "set bit"
    else:
        return "Unset bit"
    
    
print(setcheck())