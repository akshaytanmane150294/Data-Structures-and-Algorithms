




def weirdAlgo(n):
    ans = [n]
    while n > 1:
        if n & 1:
            n = (n*3)+1 
        else:
            n = n >> 1
        ans.append(n)
    return ans
print(weirdAlgo(3))