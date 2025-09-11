
def gravityFlip():
    return ' '.join(map(str, sorted(nums)))


n = input()
nums = list(map(int, input().split()))
print(gravityFlip())
