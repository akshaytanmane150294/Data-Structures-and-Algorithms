def lengthOfLongestSubstring(s):
        if len(s) == 0:
            return 0
        n = len(s)
        j = 0
        visited = set()
        for i in range(n):
            if s[i] in visited:
                visited.remove(s[j])
                j += 1
                
            visited.add(s[i])
            maxCount = max(maxCount,i-j+1)
        return maxCount
print(lengthOfLongestSubstring('pwwkew'))
# print(lengthOfLongestSubstring('dvdf'))