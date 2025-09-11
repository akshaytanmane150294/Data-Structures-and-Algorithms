# cook your dish here
for _ in range(int(input())):
    l, r = map(int, input().split())
    if l > (l-r+1):
        print(r)
    else:
        print(-1)
