def findAnagrams(s, p):
    size = len(s)
    k = len(p)
    map = {}
    result = []
    i = 0
    for m in range(k):
        map[p[m]] = map.get(p[m], 0)+1
    requiredCount = len(map)

    for j in range(size):
        if s[j] in map:
            map[s[j]] -= 1
            if map[s[j]] == 0:
                requiredCount -= 1

        if j-i+1 == k:
            if requiredCount == 0:
                result.append(i)

            if s[i] in map:
                if map[s[i]] == 0:
                    requiredCount += 1
                map[s[i]] += 1
            i += 1
    return result


s = "cbaebabacd"
p = "abc"
# s = "abab"
# p = "ab"
print(findAnagrams(s, p))
