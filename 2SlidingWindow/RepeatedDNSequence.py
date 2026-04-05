

def repeatedDNAseq(str1):
    hshset = set()
    n = len(str1)
    i = 0
    j = 0
    k = 10
    output = set()
    while j < n:
        if j-i+1 < k:
            j += 1
        elif j-i+1 == k:
            if str1[i:j+1] not in hshset:
                hshset.add(str1[i:j+1])
            else:
                output.add(str1[i:j+1])
            i += 1
            j += 1
    return output
    
print(repeatedDNAseq("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"))