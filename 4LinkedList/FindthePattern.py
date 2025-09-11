def findThePattern(str1, str2):
    n = len(str1)
    n2 = len(str2)
    # n-n2+1 = 7---> This expression controls how far the sliding window
    # should go while checking for a substring
    for i in range(n-n2+1):
        if str1[i:i+n2] == str2:
            return
    return False


str1 = "abcabdabe"
str2 = "abd"
print(findThePattern(str1, str2))
# for _ in range(int(input())):
#     str1 = str(input())
#     str2 = str(input())
#     print(findThePattern(str1, str2))
