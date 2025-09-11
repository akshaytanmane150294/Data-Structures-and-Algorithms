def trap(heights):
    n = len(heights)
    LeftMax = [0]*n
    RightMax = [0]*n

    LeftMax[0] = heights[0]
    for i in range(1, n):
        LeftMax[i] = max(LeftMax[i-1], heights[i])

    RightMax[n-1] = heights[n-1]
    for i in range(n-2, -1, -1):
        RightMax[i] = max(RightMax[i+1], heights[i])

    sum = 0
    for i in range(n):
        val = min(LeftMax[i], RightMax[i]) - heights[i]
        sum += val
    return sum


# heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
heights = [4, 2, 0, 3, 2, 5]
print(trap(heights))
