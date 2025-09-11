def dominoFliping(m, n):
    val = (m*n)//2
    return val


m, n = map(int, input().split())
print(dominoFliping(m, n))
