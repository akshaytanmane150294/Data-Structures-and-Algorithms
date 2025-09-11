

def fullBarrier(num_bar, height, y1, y2, l):
    counter = 0
    for _ in range(num_bar):
        t, x = map(int, input().split())
        if t == 1:
            if (height-y1) > x:
                l -= 1
        else:
            if y2 < x:
                l -= 1
        if l >= 1:
            counter += 1
    return counter


print(fullBarrier(6, 5, 1, 2, 3))
