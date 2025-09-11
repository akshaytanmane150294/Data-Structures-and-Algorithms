def vanyaAndFence():
    total_weight = 0
    for height in a:
        if height > h:
            total_weight += 2
        else:
            total_weight += 1
    return total_weight


n, h = map(int, input().split())
a = list(map(int, input().split()))
print(vanyaAndFence())
