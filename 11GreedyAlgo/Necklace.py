
def necklase(arr, n, k):
    i = 0
    j = 0
    k %= n
    rotate_array = arr[k:]+arr[:k]
    print(*rotate_array)


n = 5
k = 3
arr = [1, 5, 3, 4, 2]
print(necklase(arr, n, k))
# for i in range(input()):
#     n, k = map(int, input().split())
#     arr = list(map(int, input().split()))
#     necklase(arr, n, k)
