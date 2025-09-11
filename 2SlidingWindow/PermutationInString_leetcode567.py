def checkInclusion(str1, patt):
    k = len(patt)
    size = len(str1)
    i = 0
    j = 0
    map = {}
    sum_anagrams = 0

    for m in range(len(patt)):
        map[patt[m]] = map.get(patt[m], 0)+1
    Required_count = len(map)

    for j in range(size):
        if str1[j] in map:
            map[str1[j]] -= 1
            if map[str1[j]] == 0:
                Required_count -= 1

        # Window size  == k and uske ander requiredCount == 0 hai to sumAnagram increase kiya
        # window ki str map me hai kya ager wo str == 0 requiredCount bda diya hai and str ka count bda diya
        if j-i+1 == k:
            if Required_count == 0:
                sum_anagrams += 1

            if str1[i] in map:
                if map[str1[i]] == 0:
                    Required_count += 1
                map[str1[i]] += 1
            i += 1
    return True if sum_anagrams != 0 else False


patt = "ab"
str1 = "eidbaoo"
print(checkInclusion(str1, patt))
