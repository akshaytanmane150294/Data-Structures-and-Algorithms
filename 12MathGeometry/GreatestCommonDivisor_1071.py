

def greatesCommonDiv(str1, str2):
    def gcd(an1, bn2):
        while bn2:
            an1, bn2 = bn2, an1 % bn2
        return an1

    if str1 + str2 != str2 + str1:
        return ""
    
    gcd_len = gcd(len(str1), len(str2))
    return str1[:gcd_len]
print(greatesCommonDiv("ABCDEF", "ABC"))
# "ABCDEF"
# "ABC"
