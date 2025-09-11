def StackSort(arrA, n):
    stack = []
    exp = 1
    for num in arrA:
        while stack and stack[-1] == exp:
            stack.pop()
            exp += 1
        if num == exp:
            exp += 1
        elif stack and stack[-1] > num:
            return False
        else:
            stack.append(num)

    while stack and stack[-1] == exp:
        stack.pop()
        exp += 1
    return not stack


# for i in range(int(input())):
#     n = int(input())
#     arrA = list(map(int, input().split()))
arrA = [1, 2, 4, 3]
n = 4
print("yes" if StackSort(arrA, n) else "NO")
