def count(n):
    i = 1
    while i <= n:
        yield i
        i += 1


gen = count(3)

print(next(gen))  # 1
print(next(gen))  # 2
print(next(gen))  # 3
