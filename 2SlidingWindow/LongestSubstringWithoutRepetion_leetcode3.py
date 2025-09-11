
def lengthOfLongestSubsing(s):
    n = len(s)
    map = {}
    maxChar = 0
    i = 0
    for j in range(n):
        map[s[j]] = map.get(s[j], 0)+1
        # if len(map) < j-i+1:
        #     j+=1

        if len(map) == j-i+1:  # len(map) == k:
            maxChar = max(maxChar, j-i+1)

        while len(map) < j-i+1:  # len(map) > k:
            map[s[i]] -= 1
            if map[s[i]] == 0:
                del map[s[i]]
            i += 1
    return maxChar


# s = "geeksforgeeks"
# ouput = 7
# s = "abcabcbb"
# output - 3
s = "pwwkew"
print(lengthOfLongestSubsing(s))
