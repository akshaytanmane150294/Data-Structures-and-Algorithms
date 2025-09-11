

for _ in range(int(input())):
    N, K = map(int, input().split())
    A = list(map(int, input().split()))

    Motu_num = []
    Tomu_num = []

    for i in range(N):
        if i % 2 == 0:
            Motu_num.append(A[i])
        else:
            Tomu_num.append(A[i])

    Tomu_num.sort()
    Motu_num.sort(reverse=True)

    swaps = min(len(Motu_num), len(Tomu_num), K)
    for i in range(swaps):
        if Tomu_num[i] < Motu_num[i]:
            Tomu_num[i], Motu_num[i] = Motu_num[i], Tomu_num[i]
        else:
            break

    if sum(Tomu_num) > sum(Motu_num):
        print("Yes")
    else:
        print("NO")
