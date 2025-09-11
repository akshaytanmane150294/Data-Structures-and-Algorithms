def countBits(n):
    def findBainry(newn):
        if newn == 0:
            return "0"
        binarystr = ""
        while newn > 0:
            binarystr = str(newn % 2) + binarystr
            newn //= 2
        return binarystr
    res = []
    for i in range(n+1):
        countone = findBainry(i)
        if '1' in countone:
            res.append(int(countone.count('1')))
        else:
            res.append(int(countone))
    return res


# 2nd approach O(n)
def countbits2(n):
    dp = [0] * (n+1)
    sub = 1
    for i in range(1, n+1):
        if sub * 2 == i:
            sub = i
        dp[i] = dp[i-sub]+1


print(countbits2(5))
