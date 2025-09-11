

def balanceUniquearray(n):
    m = n//4
    if n % 4 != 0:
        print("NO")
    a = []
    b = []

    # First N/4 even numbers in A
    for i in range(1, m+1):
        a.append(2*i)

    # Last  N/4 odd numbers in A
    for i in range(n-1, n//2-1, -2):  # n//2 - 1 = 4-1
        a.append(i)

    # Remaining numbers go to B
    used = set(a)

    for i in range(1, n+1):
        if i not in used:
            b.append(i)

    print("YES")
    print(" ".join(map(str, a)))
    print(" ".join(map(str, b)))


balanceUniquearray(8)
