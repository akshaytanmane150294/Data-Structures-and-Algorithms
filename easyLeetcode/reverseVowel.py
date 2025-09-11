

def reverseVowel(s):
    n = len(s)
    vowel = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
    i = 0
    j = n-1
    newstrarray = [i for i in s]
    while i < j:
        if newstrarray[i] in vowel and newstrarray[j] in vowel:
            newstrarray[i], newstrarray[j] = newstrarray[j], newstrarray[i]
            i += 1
            j -= 1
        elif newstrarray[i] in vowel and newstrarray[j] not in vowel:
            j -= 1
        elif newstrarray[i] not in vowel and newstrarray[j] in vowel:
            i += 1
        else:
            i += 1
            j -= 1
    return "".join(newstrarray)


print(reverseVowel('IceCreAm'))
