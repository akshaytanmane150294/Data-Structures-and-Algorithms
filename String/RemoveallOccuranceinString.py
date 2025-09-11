

def removeAllOccuranceString(s,part):
    n = len(s)
    m = len(part)
    stk = []
    for str1 in s:
        stk.append(str1)
        if len(stk) >= m and stk[-m:] == list(part):
            for _ in range(m):
                stk.pop()    
                
    return ''.join(stk)
            
          
print(removeAllOccuranceString("daabcbaabcbc","abc"))