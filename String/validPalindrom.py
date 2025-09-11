
def isPalindrome(s):
    if len(s) == 0:
        return True
    res = [i.lower() for i in s if i.isalnum()]
    # for i in s:
    #     if i.isalpha():
    #         res.append(i.lower())
    n = len(res)
    start = 0
    end = n-1
    while start <= end:
        if res[start] != res[end]:
            return False
        start += 1
        end -= 1
    return True
print(isPalindrome("A man, a plan, a canal: Panama"))


