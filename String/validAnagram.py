

def validAnagram(str1,str2):
    n = len(str1)
    m = len(str2)
    hsh = {}
    if n >= m:
        for i in str1:
            hsh[i] = hsh.get(i,0)+1
            
        for j in str2:
            if j in hsh:
                hsh[j] -= 1
                if hsh[j] == 0:
                    del hsh[j]
    else:
        for i in str2:
            hsh[i] = hsh.get(i,0)+1
            
        for j in str1:
            if j in hsh:
                hsh[j] -= 1
                if hsh[j] == 0:
                    del hsh[j]
                    
    return True if not hsh else False
print(validAnagram("aaaa", "aasa"))   