def minWindow(s1, s2):
    size = len(s1)
    requiredCount = len(s2)
    map = {}
    i = 0
    j = 0
    start_index = 0
    windowSize = 100000

    for k in range(len(s2)):
        map[s2[k]] = map.get(s2[k], 0)+1

    if len(s2) > size:
        return ""

    while j < size:
        if s1[j] in map:
            if map[s1[j]] > 0:
                requiredCount -= 1
            map[s1[j]] -= 1
        else:
            map[s1[j]] = -1

        while requiredCount == 0:
            if windowSize > j-i+1:
                windowSize = j-i+1
                start_index = i
            map[s1[i]] += 1

            if map[s1[i]] > 0:
                requiredCount += 1
            i += 1
        j += 1
    return "" if windowSize == 100000 else s1[start_index:start_index+windowSize]


s1 = "baccaccb"
s2 = "acbc"
# s1 = "ab"
# s2 = "a"
print(minWindow(s1, s2))
