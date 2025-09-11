import heapq


def reorganizeString(s):
    map = {}
    n = len(s)
    for i in range(len(s)):
        map[s[i]] = map.get(s[i], 0)+1
    values = []
    for key, val in map.items():
        values.append((-val, key))
    heapq.heapify(values)
    resultStr = ""
    checkStr = ""
    while values:
        temp = []
        for i in range(2):
            if values:
                val = heapq.heappop(values)
                new_val = val[0]+1
                new_str = val[1]
                temp.append((new_val, new_str))
        for f in temp:
            if abs(f[0]) > 0:
                heapq.heappush(values, f)
            add_str = f[1]
            if checkStr is not add_str:
                resultStr += add_str
                checkStr = add_str
            else:
                break
    return resultStr if len(s) == len(resultStr) else ""


# s = "vvvlo"
# s = "aab"
s = "aaab"
print(reorganizeString(s))
