
def xorConceptQues(c):
    ans = c.bit_length() 
    a = 0
    b = 0
    res = []
    for i in range(ans):
        if c & (1 << i):
            res.append(i)
        else:
            a |= 1 << i
            b |= 1 << i
            
    sz = 1 << len(res)
    ans = float('-inf')
    
    for mask in range(sz):
        a_copy = a
        b_copy = b
        for j in range(len(res)):
            if mask & (1 << j):
                a_copy |= (1 << res[j])
            else:
                b_copy |= (1 << res[j])
        ans = max(ans, a_copy * b_copy)
    return ans          
print(xorConceptQues(5))