for _ in range(int(input())):
    n = int(input())

    come = list(map(int, input().strip().split()))
    go = list(map(int, input().strip().split()))

    maxcount = 0
    time = 0
    count = 0
    while time <= max(max(come), max(go)):
        if time in come:
            count += come.count(time)
        if time in go:
            count -= go.count(time)
        if count > maxcount:
            maxcount = count
        time += 1
    print(maxcount)
