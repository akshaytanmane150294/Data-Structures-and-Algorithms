
def jumptoEnd(N, arr):
    goal = N-1
    ans = 0
    for i in range(N-2, -1, -1):
        if i + arr[i] >= goal:
            ans += 1
            goal = arr[i]

    if goal == 0:
        return ans
    else:
        return -1


    # T = int(input())
    # for i in range(T):
    #     N = int(input())
    #     arr = list(map(int, input().split()))
N = 6
arr = [2, 2, 2, 2, 1, 0]
# N = 5
# arr = [2, 0, 1, 1, 0]
print(jumptoEnd(N, arr))
