def longestKSubstr(s, k):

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


# s = "eceba"
# k = 3
s = "WORLD"
k = 4
print(longestKSubstr(s, k))
