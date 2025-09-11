

def fitToplay(n, arr):
    minGoal = arr[0]
    maxGoal = 0
    for i in range(n):
        if arr[i] < minGoal:
            minGoal = arr[i]
        elif arr[i] - minGoal > maxGoal:
            maxGoal = arr[i] - minGoal
    if maxGoal > 0:
        return maxGoal
    else:
        return "UNFIT"


n = 5
# arr = [3, 7, 1, 4, 2, 4]
arr = [4, 3, 2, 2, 3]
print(fitToplay(n, arr))
