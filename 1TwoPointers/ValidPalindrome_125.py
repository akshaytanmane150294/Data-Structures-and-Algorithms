import re


def isPalindrome(str):
    # Remove spaces
    s = str.replace(" ", "")
    # Remove special characters using regular expression
    s = re.sub(r'[^A-Za-z0-9]', '', s).lower()
    i = 0
    n = len(s)
    for j in range(n-1, -1, -1):
        # if s[i] != s[j]:
        #     return False
        # i += 1
        # j -= 1
        if s[i] == s[j]:
            i += 1
            j -= 1
        else:
            return False
    return True


str = "race a car"
print(isPalindrome(str))
