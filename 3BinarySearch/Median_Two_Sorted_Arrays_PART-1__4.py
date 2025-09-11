

def MedianTwoSorted(nums1, nums2):
    n = len(nums1)
    m = len(nums2)
    i = 0
    j = 0
    k = 0
    result = [0]*(m+n)

    while i < n and j < m:
        if nums1[i] < nums2[j]:
            result[k] = nums1[i]
            i += 1
            k += 1
        else:
            result[k] = nums2[j]
            j += 1
            k += 1

    while i < n:
        result[k] = nums1[i]
        i += 1
        k += 1
    while j < m:
        result[k] = nums2[j]
        j += 1
        k += 1

    size = m+n
    if size % 2 == 1:
        return result[size//2]
    else:
        return (result[size//2] + result[(size//2)-1])/2


nums1 = [1, 2]
nums2 = [3, 4]
# print(MedianTwoSorted(nums1, nums2))

# 2 WITHOUT SPACE


def MedianTwoSortedWithoutSpace(nums1, nums2):
    n = len(nums1)
    m = len(nums2)

    size = m+n

    idx1 = size//2-1
    element1 = idx1

    idx2 = size//2
    element2 = idx2
    i = 0
    j = 0
    k = 0
    while i < n and j < m:
        if nums1[i] < nums2[j]:
            if (k == idx1):
                element1 = nums1[i]

            if (k == idx2):
                element2 = nums1[i]
            i += 1
        else:
            if (k == idx1):
                element1 = nums2[j]
            if (k == idx2):
                element2 = nums2[j]
            j += 1
        k += 1

    while i < n:
        if k == idx1:
            element1 = nums1[i]
        if k == idx2:
            element2 = nums1[i]
        i += 1
        k += 1

    while j < m:
        if k == idx1:
            element1 = nums2[j]
        if k == idx2:
            element2 = nums2[j]
        j += 1
        k += 1

    if size % 2 == 1:
        return element2
    else:
        return (element1+element2)/2


# nums1 = [1, 2]
# nums2 = [3, 4]
nums1 = [1, 3]
nums2 = [2]
print(MedianTwoSortedWithoutSpace(nums1, nums2))
