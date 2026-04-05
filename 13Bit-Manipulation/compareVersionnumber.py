


def compareversionnumber(ver1, ver2):
    ver1 = ver1.split('.')
    ver2 = ver2.split('.')
    
    n = len(ver1)
    m = len(ver2)
    
    i = 0
    j = 0
    while i <= n-1 and j <= m-1:
        if int(ver1[i]) < int(ver2[j]):
            return -1
        elif int(ver1[i]) > int(ver2[j]):
            return 1
        i += 1
        j += 1
        
    while j < m:
        if 0 < int(ver2[j]):
            return -1
        j += 1
        
    while i < n:
        if int(ver1[i]) > 0:
            return 1
        i += 1
        
    return 0
print(compareversionnumber("1.0.1","1"))



# remember ager while loop lga rha ho tab

# 1) Array ya String len me i < n and j < m  strictly kam
# 2) Array ya String len me i <= n-1 and j <= m-1 barabar tak 