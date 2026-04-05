
def validChar(totalCharcount, minchr, maxchar):
    if totalCharcount < minchr:
        return minchr - totalCharcount 
    elif totalCharcount > maxchar:
        return totalCharcount - maxchar
    else:
        return 0

def validleast(hsh):
    count = 0
    if hsh['lowercase'] == 0:
        count += 1
    if hsh['uppercase'] == 0:
        count += 1
    if hsh['digit'] == 0:
        count += 1
    return count

def repeatFix(passw):
    n = len(passw)
    i = 0
    change = 0
    while i < n:
        j = i
        
        while j < n and passw[i] == passw[j]:
            j += 1
        
        length = j - i
        if length >= 3:
            change += length // 3
        
        i = j  
    return change
        
        
def strongPassword(passw):
    hsh = {"lowercase": 0,
            "uppercase": 0,
            'totalcount':0,
            'digit':0 }
    
    stk = [val for val in passw]

    for val in stk:
        if val.islower() or val.isupper():
            if val.islower():
                hsh['lowercase'] += 1
            elif val.isupper():
                hsh['uppercase'] += 1
            hsh['totalcount'] += 1
            
        elif val.isdigit():
            hsh['digit'] += 1
    
    totalCharcount = hsh['totalcount']
    
    minOperation = validChar(totalCharcount, 6, 20)
    minOperleast = validleast(hsh)
    minContinuefix = repeatFix(passw)
    
    return max(minOperation, minOperleast,minContinuefix)
print(strongPassword("1337C03A1"))            
