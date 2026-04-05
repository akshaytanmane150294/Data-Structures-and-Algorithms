
def permutationPrac(s, out, res):
    if len(s) == 0:
        res.append(out)
        return
    hsh = set()
    for i in range(len(s)):
        if s[i] not in hsh:
            hsh.add(s[i])
            newip = s[:i]+ s[i+1:]
            newop = out + s[i]
            permutationPrac(newip, newop, res)
    return res
def solve(str):
    out = ''
    res = []
    return permutationPrac(str, out, res)
print(solve("abc"))