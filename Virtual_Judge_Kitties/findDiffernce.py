def findTheDifference(s, t):
    if s is None:
        return t
    else:
        hsh = {}
        for i in t:
            hsh[i] = hsh.get(i, 0)+1
        for i in s:
            if i in t:
                hsh[i] -= 1
                if hsh[i] == 0:
                    del hsh[i]
        return ''.join(map(str, hsh.keys()))


s = "aabc"
t = "aaabce"
print(findTheDifference(s, t))
