
def AntonandDanik():
    hsh = {}
    hsh2 = {'A': "Anton", 'D': 'Danik'}
    for i in newString:
        hsh[i] = hsh.get(i, 0)+1
    if len(hsh) > 1:
        if hsh['A'] > hsh["D"]:
            return 'Anton'
        elif hsh['A'] < hsh['D']:
            return 'Danik'
        else:
            return "Friendship"
    else:
        for k in hsh.keys():
            for k2 in hsh2.keys():
                if k == k2:
                    return hsh2[k]


n = map(int, input())
newString = map(str, input())
print(AntonandDanik())
