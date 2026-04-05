def insertInterval(Ints, newInt):
    
    i = 0
    res = []
    n = len(Ints)
    while i < n and Ints[i][1] < newInt[0]:
        res.append(Ints[i])
        i += 1
    
    if i == n:
        res.append(newInt)
        return res
    
    while i < n and Ints[i][0] <= newInt[1]:
        newInt[0] = min(newInt[0], Ints[i][0])
        newInt[1] = max(newInt[1], Ints[i][1])
        i += 1
    res.append(newInt)
    
    while i < n:
        res.append(Ints[i])
        i += 1
    return res
print(insertInterval([[1, 3], [4, 5], [6, 7], [8, 10]],[5, 6]))
