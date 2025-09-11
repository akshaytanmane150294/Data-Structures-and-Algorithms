
def buyASovel():
    for i in range(1, 10):
        total = num * i
        if total % 10 == 0 or total % 10 == r:
            return i


num, r = map(int, input().split())
print(buyASovel())
