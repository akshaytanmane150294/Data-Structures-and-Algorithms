def reverseString(s):
    start = 0
    end = len(s)-1
    while start < end:
        temp = s[start]
        s[start] = s[end]
        s[end] = temp
    return s
print(reverseString(["h","e","l","l","o"]))