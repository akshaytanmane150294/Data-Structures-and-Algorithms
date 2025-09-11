

def serejaAndDima():
    val1 = 0
    val2 = 0
    left = 0
    right = n - 1
    turn = 0
    while left <= right:
        if nums[left] > nums[right]:
            chosen = nums[left]
            left += 1
        else:
            chosen = nums[right]
            right -= 1

        if turn % 2 == 0:
            val1 += chosen
        else:
            val2 += chosen
        turn += 1
    return [val1, val2]


n = int(input())
nums = list(map(int, input().split()))
result = (serejaAndDima())
print(result[0], result[1])
