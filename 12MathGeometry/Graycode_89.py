

def graycode(n):
    if n == 1:
        bres = []
        bres.append('0')
        bres.append('1')
        return bres
    res = []
    res = graycode(n-1)
    myres = []
    for i in range(len(res)):
        myres.append("0"+res[i])
    for j in range(len(res)-1, -1, -1):
        myres.append('1'+res[j])
    return myres


# 2nd approach
def graycode2(n):
    # << means 2^n
    size = 1 << n
    res = []
    for i in range(size):
        res.append(i ^ (i >> 1))
    return res


print(graycode2(3))
