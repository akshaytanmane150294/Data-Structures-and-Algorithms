def totalFruit(fruits):
    size = len(fruits)
    k = 2
    maxFruits = 0
    i = 0
    map = {}
    for j in range(size):
        map[fruits[j]] = map.get(fruits[j], 0)+1

        while len(map) > k:
            map[fruits[i]] -= 1
            if map[fruits[i]] == 0:
                del map[fruits[i]]
            i += 1
        maxFruits = max(maxFruits, j-i+1)
    return maxFruits


fruits = [0, 1, 2, 2]
print(totalFruit(fruits))
