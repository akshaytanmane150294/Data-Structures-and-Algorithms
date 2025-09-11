
# last index ----> hsh[-1*(i+1)]

for _ in range(int(input())):
    n = int(input())
    hsh = [0]*n
    for i in range(n//2):
        # starting index
        hsh[i] = n-(2*i)
        # last index
        hsh[-1*(i+1)] = n-(2*i)-1
    if n % 2 != 0:
        hsh[n//2] = 1
    ans = ' '.join(str(x) for x in hsh)
    print(ans)
