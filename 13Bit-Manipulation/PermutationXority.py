

def permutationXority(n):
    if n == 2:
        return -1
    else:
        arr = [i for i in range(1, n+1)]
        if n % 2 == 0:
            arr.insert(1, n)  # list.insert(index, element)
            arr = arr[:-1]
        print(*arr)
    return arr


permutationXority(6)
