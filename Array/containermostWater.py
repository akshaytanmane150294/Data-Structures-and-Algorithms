def maxArea(height):
        n = len(height)
        i = 0
        j = n-1
        maxCount = 0
        while i < j:
            if height[i] > height[j]:
                maxCount = max(maxCount,height[j]*(j-i))
                j -= 1
            else:
                maxCount = max(maxCount,height[i]*(j-i))
                i += 1
        return maxCount
print(maxArea([1,8,6,2,5,4,8,3,7]))