

def minWindowSubtring(s1, s2):
    n = len(s1)
    m = len(s2)
    reqcount = len(s2)
    j = 0
    i = 0
    start_index = 0
    windowSize = 100000
    hsh = {}

    for i in range(m):
        hsh[s2[i]] = hsh.get(s2[i], 0)+1

    if m > n:
        return ""

    while j < n:
        if s1[j] in hsh:
            if hsh[s1[j]] > 0:
                reqcount -= 1
            hsh[s1[j]] -= 1
        else:
            hsh[s1[j]] = -1

        while reqcount == 0:
            if windowSize > j-i+1:
                windowSize = j-i+1
                start_index += i
            hsh[s1[i]] += 1

            if hsh[s1[i]] > 0:
                reqcount += 1
            i += 1
        j += 1
    return "" if windowSize == 100000 else s1[start_index:start_index+windowSize]

# 2nd Approach


def sliding_window_min_window(S, T):
    from collections import defaultdict

    targetCount = defaultdict(int)

    for c in T:
        targetCount[c] += 1

    windowCount = defaultdict(int)
    left = 0
    count = 0
    min_len = float('inf')
    start = 0

    for right, c in enumerate(S):
        if c in targetCount:
            windowCount[c] += 1
            if windowCount[c] <= targetCount[c]:
                count += 1

        while count == len(T):
            if right - left + 1 < min_len:
                min_len = right - left + 1
                start = left
            if S[left] in targetCount:
                windowCount[S[left]] -= 1
                if windowCount[S[left]] < targetCount[S[left]]:
                    count -= 1
            left += 1

    return S[start:start + min_len] if min_len != float('inf') else "-1"


s1 = "baccaccb"
s2 = "acbc"
print(minWindowSubtring(s1, s2))
