


def stringCompressoin(char):
    n = len(char)
    idx = 0
    i = 0
    while i < n:
        ch = char[i]
        count = 0
        while i < n and char[i] == ch:
            count += 1
            i += 1
        if count == 1:
            char[idx] = ch
            idx = idx + 1
        else:
            char[idx] = ch
            idx = idx + 1
            countstr = str(count)
            for dig in countstr:
                char[idx] = dig
                idx = idx+1
    return idx
print(stringCompressoin(["a","a","b","b","c","c","c"]))