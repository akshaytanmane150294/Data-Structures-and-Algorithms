

def magnetGroup():
    counter = 1
    for i in range(1, n):
        if nums[i] != nums[i-1]:
            counter += 1
    return counter


n = int(input())
nums = []
for i in range(n):
    nums.append(int(input()))
print(magnetGroup())
