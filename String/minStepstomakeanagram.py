


def minStepanagram(s, t):
    count = 0
    hsh1 = {}
    for i in range(len(s)):
        hsh1[s[i]] = hsh1.get(s[i], 0)+1
        
    hsh2 = {}
    for j in range(len(t)):
        hsh2[t[j]] = hsh2.get(t[j], 0)+1
        
    for val in hsh1:
        if val not in hsh2:
            count += hsh1[val]
        else:
            if hsh1[val] > hsh2[val]:
                count += hsh1[val] - hsh2[val]
    return count
        
print(minStepanagram('leetcode', 'practice'))