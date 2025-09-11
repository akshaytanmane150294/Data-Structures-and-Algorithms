

def ValeraHorse():
    hsh = {}
    for i in nums:
        hsh[i] = hsh.get(i, 0)+1
    if len(hsh.keys()) == 2:
        values = list(hsh.values())
        if all(v == values[0] for v in hsh.values()):
            same_value = values[0]
            return same_value
    return max(hsh.values())-1


nums = input().split()
print(ValeraHorse())

# 81170865 673572653 756938629 995577259

# 7 7 7 7

#   9
