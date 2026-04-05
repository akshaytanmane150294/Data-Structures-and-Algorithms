
def lcs(word1,word2,n,m):

    if n == 0: # insert all
        return m
    if m == 0: # delete all
        return n
    
    if word1[n-1] == word2[m-1]:
        return lcs(word1, word2, n-1, m-1)
    else:
        delete = 1+lcs(word1, word2, n-1, m)
        insert = 1+lcs(word1, word2, n, m-1) 
        replace = 1+lcs(word1, word2, n-1, m-1)
        return min(insert, delete, replace)

def minDistance( word1: str, word2: str) -> int:
    n = len(word1)
    m = len(word2)
    
    return lcs(word1, word2, n, m)
print(minDistance("intention", "execution"))