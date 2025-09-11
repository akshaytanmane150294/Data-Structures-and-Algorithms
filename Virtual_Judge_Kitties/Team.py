

def teamPlayer():

    count = 0
    for nums_i in nums:
        prev = 0
        for j in nums_i:
            if int(j) == 1:
                prev += 1
        if prev >= 2:
            count += 1
    return count


n = int(input())
nums = []
for i in range(n):
    nums.append(input().split())
print(teamPlayer())
