def characterReplacement(s, k):
    size = len(s)
    maxCount = 0
    i = 0
    map = {}
    for j in range(size):
        map[s[j]] = map.get(s[j], 0) + 1

        while j-i+1 - max(map.values()) > k:
            map[s[i]] -= 1
            i += 1
        maxCount = max(maxCount, j-i+1)
    return maxCount


# s = "AABABBA"
# k = 1
# s = "ABAB"
# k = 2
# s = "AAAA"
# k = 2
s = "ABABBA"
k = 2
print(characterReplacement(s, k))
