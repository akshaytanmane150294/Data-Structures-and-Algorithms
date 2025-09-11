def intersect(nums1, nums2):

    n = len(nums1)
    result = []
    map = {}
    for i in range(n):
        map[nums1[i]] = map.get(nums1[i], 0)+1

    for j in nums2:
        if j in nums1:
            if map[j] != 0:
                map[j] -= 1
                result.append(j)
    return result


nums1 = [4, 9, 5]
nums2 = [9, 4, 9, 8, 4]
# print(intersect(nums1, nums2))


# Approach 2

def intersect1(nums1, nums2):
    nums1.sort()
    nums2.sort()
    n = len(nums1)
    m = len(nums2)
    i = 0
    j = 0
    result = []
    while i < n and j < m:
        if nums1[i] == nums2[j]:
            result.append(nums1[i])
            i += 1
            j += 1
        elif nums1[i] > nums2[j]:
            j += 1
        else:
            i += 1
    return result


# nums1 = [4, 9, 5]
# nums2 = [9, 4, 9, 8, 4]
nums1 = [1, 2, 2, 1]
nums2 = [2, 2]
print(intersect1(nums1, nums2))
