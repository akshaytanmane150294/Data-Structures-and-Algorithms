
def divideTwointeger(divend, divsor):
    
    # simple way handle sign 
    # if str(divsor)[0] == "-":
    #     sign = -1
    # else:
    #     sign = 1
    if divend == -2**31 and divsor == -1:
        return 2**31- 1
    
    sign = -1 if (divend < 0) ^ (divsor < 0) else 1
        
    divend = abs(divend)
    divsor = abs(divsor)
    quotient = 0
    
    while divend >= divsor: 
        temp = divsor
        multiple = 1
        
        while divend >= (temp << 1): 
            temp <<= 1           
            multiple <<= 1      
            
        divend -= temp     
        quotient += multiple 
        
    return sign * quotient 

print(divideTwointeger(10,3))



# 10 ---> 1010 
# 3       0011
#     ----------
# 9        1001
        
# 7  ---> 0111 
# 3       0011 
#     ---------
# 7        0111
         
# 3  ---> 0011