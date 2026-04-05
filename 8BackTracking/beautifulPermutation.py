def beautiful_permutation(n):
    if n == 1:
        print(1)
        return
    if n == 2 or n == 3:
        print("IMPOSSIBLE")
        return
    evens = []
    odds = []
    for i in range(1, n+1):
        if i % 2 == 0:
            evens.append(i)
        else:
            odds.append(i)
    print(*evens, *odds)

# Input
n = int(input())
beautiful_permutation(n)
