def backspaceCompare(s, t):
    n = len(s)
    m = len(t)

    def commonfunc(k, l):
        i = 0
        temp = ""
        while i < l:
            if k[i] != "#":
                temp += k[i]
            elif len(temp) > 0:
                temp = temp[:-1]
            i += 1
        return temp

    str1 = commonfunc(s, n)
    str2 = commonfunc(t, m)
    return str1 == str2


s = "xywrrmp"
t = "xywrrmu#p"
# print(backspaceCompare(s, t))


def backspaceCompareseond(s, t):
    m = len(s)
    n = len(t)

    i = m-1
    j = n-1

    skip_s = 0
    skip_t = 0

    while (i >= 0 and j >= 0):
        while i >= 0:
            if s[i] == '#':
                skip_s += 1
                i -= 1
            elif skip_s > 0:
                skip_s -= 1
                i -= 1
            else:
                break

        while j >= 0:
            if t[j] == '#':
                skip_t += 1
                j -= 1
            elif skip_t > 0:
                skip_t -= 1
                j -= 1
            else:
                break
        firstchar = "$" if i < 0 else s[i]
        secondchar = "$" if j < 0 else t[j]

        if firstchar != secondchar:
            return False
        i -= 1
        j -= 1
    return True


s = "xywrrmp"
t = "xywrrmu#p"
print(backspaceCompareseond(s, t))
