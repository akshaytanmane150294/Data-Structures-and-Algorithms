
def solve(str1, str2, n):
    for i in range(n):
        if str1[i].lower() == str2[i].lower():
            continue
        elif str1[i].lower() > str2[i].lower():
            return 1
        else:
            return -1
    return 0


def patyaAndString():
    n = len(str1)
    if str1.lower() == str2.lower()[::-1]:
        return 0
    else:
        return solve(str1, str2, n)


str1 = input()
str2 = input()
print(patyaAndString())
