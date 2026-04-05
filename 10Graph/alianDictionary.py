





def alianDictionary(dict, n, k):
    adjlist = {i:[] for i in range(k)}
    
    for i in range(n-1):
        str1 = dict[i]
        str2 = dict[i+1]
        j = 0
        k = 0
        while j < len(str1) and k < len(str2) and str1[j] == str2[k]:
            j += 1
            k += 1
        
        adjlist[str1[j]-'a'].append(str1[k]-'a')
        