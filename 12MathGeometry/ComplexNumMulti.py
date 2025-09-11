

def complexNumberMultiply(string1, string2):
    # Formula = (a + bi) * (c+di) = (ac-bd) + (bc+ad)i
    numstr1 = string1.split('+')
    numstr2 = string2.split('+')

    a = int(numstr1[0])
    c = int(numstr2[0])
    b = int(numstr1[1][:-1])
    d = int(numstr2[1][:-1])

    res = ""
    res += str((a*c) - (b*d))
    res += "+"
    res += str((b*c) + (a*d))
    res += "i"
    return res


string1 = '1+1i'
string2 = '1+1i'
print(complexNumberMultiply(string1, string2))
