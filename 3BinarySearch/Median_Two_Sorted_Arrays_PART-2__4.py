def MedianTwoSorted(nums1, nums2):
    n = len(nums1)
    m = len(nums2)
    if n > m:
        return MedianTwoSorted(nums2, nums1)

    left = 0
    right = n

    while left <= right:
        px = left + (right-left)//2
        py = (m+n+1)//2 - px

        # left half
        x1 = float('-inf') if px == 0 else nums1[px-1]
        x2 = float('-inf') if py == 0 else nums2[py-1]

        # right half
        x3 = float('inf') if px == n else nums1[px]
        x4 = float('inf') if py == m else nums2[py]
        if x1 <= x4 and x2 <= x3:
            if ((m+n) % 2 == 1):
                return max(x1, x2)
            else:
                return (max(x1, x2) + min(x3, x4))/2

        if x1 > x4:
            right = px - 1
        else:
            left = px + 1
    return -1


# nums1 = [1, 2]
# nums2 = [3, 4]
nums1 = [1, 3]
nums2 = [2]
print(MedianTwoSorted(nums1, nums2))
