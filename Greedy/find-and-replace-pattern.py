
def findandreplace(patterns):
    hsh = {}
    res = []
    idx = 0
    for s in patterns:
        if s not in hsh:
            hsh[s] = idx
            idx += 1
        res.append(hsh[s])    
    return res

def solve(words, patts):
    p = findandreplace(patts)
    ans = []
    for w in words: 
        if findandreplace(w) == p:
            ans.append(w)
    return ans       
# print(solve(["abc","deq","mee","aqq","dkd","ccc"],'abb'))



def oneto_onemapping(words, patterns):
    res = []
    for word in words:
        if len(word) != len(patterns):
            continue
        
        p2w = {}
        w2p = {}
        valid = True
        
        for p, w in zip(word, patterns):
            if p in p2w and p2w[p] != w:
                valid = False
                break
            
            if w in w2p and w2p[w] != p:
                valid = False
                break
            
            p2w[p] = w
            w2p[w] = p
        if valid:
            res.append(word)
    return res

print(oneto_onemapping(["abc","mee","aqq","dkd","ccc"],'abb'))