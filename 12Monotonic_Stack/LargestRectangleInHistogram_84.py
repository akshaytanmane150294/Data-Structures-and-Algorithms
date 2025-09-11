def largestHistogram(heights):
    n = len(heights)
    right = [0]*n
    left = [0]*n
    stk = []

    # right smallest element
    for i in range(n-1, -1, -1):
        while stk and heights[stk[-1]] >= heights[i]:
            stk.pop()
        if not stk:
            right[i] = n
        else:
            right[i] = stk[-1]
        stk.append(i)

    while stk:
        stk.pop()

        # left smallest element
    for i in range(n):
        while stk and heights[stk[-1]] >= heights[i]:
            stk.pop()
        if not stk:
            left[i] = -1
        else:
            left[i] = stk[-1]
        stk.append(i)

    while stk:
        stk.pop()
    # Formula
    ans = 0
    for i in range(n):
        width = right[i] - left[i] - 1
        currArea = heights[i]*width
        ans = max(ans, currArea)
    return ans


heights = [2, 6, 8, 4]
print(largestHistogram(heights))
