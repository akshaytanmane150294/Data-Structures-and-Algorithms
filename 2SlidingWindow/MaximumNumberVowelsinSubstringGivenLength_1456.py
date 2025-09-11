def maxVowels(s, k):
    size = len(s)
    vowel = ['a', 'e', 'i', 'o', 'u']
    maxCount = 0
    count = 0
    i = 0
    for j in range(size):
        if s[j] in vowel:
            count += 1

        if j-i+1 == k:
            maxCount = max(maxCount, count)
            if s[i] in vowel:
                count -= 1
            i += 1

    return maxCount


# s = 'abciiidef'
# k = 3
# s = "leetcode"
# k = 3
s = "aeiou"
k = 2
print(maxVowels(s, k))
