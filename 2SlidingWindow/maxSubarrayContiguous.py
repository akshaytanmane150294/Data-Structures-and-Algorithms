# cook your dish here
def arrsum(list):
    sum = 0
    for i in list:
        sum += i
    return sum


def maxmum(arr):
    n = len(arr)
    i = 0
    j = 0
    maxcount = 0
    while j < n:
        val = arrsum(arr[:j+1])
        if val > maxcount:
            maxcount = max(maxcount, val)
        j += 1
    return maxcount


arr = [10, -1, -2, -3, 10]
print(maxmum(arr))
