

def arrayColouring(arr):
    n = len(arr)
    sumarr = sum(arr)
    count = 0
    i = 0
    while arr and n > i:
        sumarr -= arr[i]
        count += arr[i]
        if count % 2 == 0 and sumarr % 2 == 0:
            return "YES"
        i += 1
    return "NO"


for _ in range(int(input())):
    n = int(input())
    arr = list(map(int, input().split()))
    print(arrayColouring(arr))
