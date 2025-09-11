
import collections

# 1nd Approach


def maxPointLIne(arr):
    n = arr
    res = 0
    for i in range(len(n)):
        p1 = arr[i]
        hsh = collections.defaultdict(int)
        for j in range(i+1, len(n)):
            p2 = arr[j]
            if p1[0] == p2[0]:
                slope = float('inf')
            else:
                slope = (p2[1] - p1[1])/(p2[0] - p1[0])
            hsh[slope] += 1
            res = max(res, hsh[slope]+1)
    return res

# 2nd Approach


def maxpointonLine(arr):
    n = len(arr)
    if n == 1:
        return 1
    result = 0
    count = 0
    for i in range(n):  # p1(x1,y1)
        for j in range(i+1, n):  # p2(x2,y2)
            count = 2
            dx = arr[j][0] - arr[i][0]  # (x2-x1)
            dy = arr[j][1] - arr[i][1]  # (y2-y1)

            for k in range(n):
                if k != i and k != j:
                    dx_ = arr[k][0] - arr[i][0]
                    dy_ = arr[k][1] - arr[i][1]
                    if dy_ * dx == dx_*dy:
                        count += 1
            result = max(result, count)
    return result


arr = [[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]
print(maxPointLIne(arr))
