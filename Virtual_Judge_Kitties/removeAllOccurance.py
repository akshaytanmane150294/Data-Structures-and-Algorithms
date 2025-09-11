def removeAllOccurancefromString(string,part):
    n = len(part)
    stk = []
    for i in string:
        stk.append(i)
        while len(stk) >= n and stk[-n:] == list(part):
            for i in range(n):
                stk.pop()
    return ''.join(stk)
# print(removeAllOccurancefromString("daabcbaabcbc","abc"))



def removeAllOccuranceString(string,part):
    result = ""
    i = 0
    while i < len(string):
        if string[i: i+ len(part)] == part:
            i += len(part)
        else:
            result += string[i]
            i += 1
    return result
print(removeAllOccuranceString('abcabcabc',"ab"))
            