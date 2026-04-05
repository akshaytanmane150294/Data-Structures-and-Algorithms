

def utfValidation(data):
    adlist = {i : [] for i in range(1,5)}
    octectnumber = [['00000000'],
                    ['11000000', '10000000'],
                    ['11100000','10000000','10000000'],
                    ['11110000','10000000','10000000','10000000']]
    
    for u,v in zip(adlist, octectnumber):
        adlist[u] = v
        
    temp = [0] * len(data)
    i = 0
    for val in data:
        bit = 0
        ans = ''
        while val:
            bit = val & 1
            ans = str(bit) + ans 
            val >>= 1
            
        if len(ans) < 8:
            bitlen = 8 - len(ans)
            temp[i] = ('0'*bitlen) + ans
        else:
            temp[i] = ans
        i += 1
    
    idx = temp[0][:4].count("1")
    for i in range(len(adlist[idx])):
        if temp[i][:4] != adlist[idx][i][:4]:
            return False
    return True
    
print(utfValidation([235,140,4]))
        

