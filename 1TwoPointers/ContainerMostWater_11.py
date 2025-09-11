

def maxArea(heights):
    size = len(heights)
    i = 0
    j = size-1
    maxArea = 0
    while i < j:
        minHeight = min(heights[i], heights[j])
        width = (j-i)
        areaOfHeight = minHeight * width

        if heights[i] < heights[j]:
            i += 1
        else:
            j -= 1

        maxArea = max(maxArea, areaOfHeight)
    return maxArea


heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]
print(maxArea(heights))
