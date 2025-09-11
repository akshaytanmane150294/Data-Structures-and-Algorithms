

for _ in range():
    n = int(input())
    arr = list(map(int, input().split()))
    l1 = []
    l2 = []
    for i in range(n):
        if arr[i] > n:
            l1.append(i)

    for i in range(n, 2*n):
        if arr[i] <= n:
            l2.append(i)

    count = 0
    for i in range(len(l1)):
        count += (l2[i]-l1[i])
    print(count)
