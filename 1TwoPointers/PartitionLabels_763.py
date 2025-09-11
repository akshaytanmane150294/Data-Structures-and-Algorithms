def partitionLabels(str):
    n = len(str)
    map = {}
    result = []
    i = 0
    maxImp = 0
    prev = -1
    for m in range(n):
        map[str[m]] = m

    for j in range(n):
        maxImp = max(maxImp, map[str[j]])
        if maxImp == j:
            result.append(maxImp-prev)
            prev = maxImp
            i = j+1
    return result


str = "eccbbbbdec"
print(partitionLabels(str))
