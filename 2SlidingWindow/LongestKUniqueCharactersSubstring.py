def LongestKUniqueCharactersSubsing(s, k):
    size = len(s)
    map = {}
    i = 0
    j = 0
    count = 1
    maxCount = 0

    while j < size:

        if s[j] in map:
            map[s[j]] += 1
        else:
            map[s[j]] = 1

        if len(map) < k:
            j += 1
        elif len(map) == k:
            maxCount = max(maxCount, j-i+1)
            j += 1
        elif len(map) > k:
            while len(map) > k:
                map[s[i]] -= 1
                if map[s[i]] == 0:
                    del map[s[i]]
                i += 1
    return -1 if maxCount == 0 else maxCount


s = "aabacbebebe"
k = 3
print(LongestKUniqueCharactersSubsing(s, k))


def longestKSubstr(self, s, k):

    size = len(s)
    map = {}  # Dictionary to keep track of character counts
    i = 0  # Left pointer of the window
    max_count = 0  # To keep track of the maximum length of the substring with exactly k unique characters

    for j in range(size):  # Right pointer of the window
        # Add the current character to the dictionary and update its count
        map[s[j]] = map.get(s[j], 0) + 1

        # If we have more than k unique characters, shrink the window from the left
        while len(map) > k:
            map[s[i]] -= 1
            if map[s[i]] == 0:
                del map[s[i]]
            i += 1

        # If we have exactly k unique characters, update the maximum length
        if len(map) == k:
            max_count = max(max_count, j - i + 1)

        # Return the result
    return -1 if max_count == 0 else max_count
