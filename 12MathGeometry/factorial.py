def trailingZeroes(num) -> int:
    # arr = [0]*(n+1)
    # arr[0] = 0
    # arr[1] = 1
    # for i in range(2, n+1):
    #     arr[i] =  arr[i-1] * i
    # num = arr[n]
    count = 0
    while num:
        num //= 5
        count += num
    return count
print(trailingZeroes(35))