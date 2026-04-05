
def simplifyPath(str1):
    out = str1.split('/')
    stk = []
    
    for val in out:
        if val == '' or val == '.':
            continue
        elif val == '..':
            if stk:
                stk.pop(-1)
        else:
            stk.append(val)
    return '/' + '/'.join(map(str,stk))
   
print(simplifyPath("/home/user/Documents/../Pictures"))
