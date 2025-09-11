import heapq


def maxScore(nums1, nums2, k):
    n = len(nums1)
    """Sorting both array desc order me
       but nums2 ke according"""

    # for i in range(len(nums1)):
    #     for j in range(i+1, len(nums1)):
    #         if nums2[i] < nums2[j]:
    #             nums1[i], nums1[j] = nums1[j], nums1[i]
    #             nums2[i], nums2[j] = nums2[j], nums2[i]
    # print(nums1, nums2)

    """Sorting both array desc order me
    but nums2 ke according using - Lambda"""

    result_array = sorted(
        range(len(nums2)), key=lambda i: nums2[i], reverse=True)
    nums1_sorted = [nums1[i] for i in result_array]
    nums2_sorted = [nums2[i] for i in result_array]

    print(nums1_sorted, nums2_sorted)
    ksum = 0
    heap = []
    for i in range(0, k-1+1):
        ksum += nums1_sorted[i]
        heapq.heappush(heap, nums1_sorted[i])

    result = ksum * nums2_sorted[k-1]
    for i in range(k, n):
        pop_element = heapq.heappop(heap)
        ksum += nums1_sorted[i] - pop_element
        heapq.heappush(heap, nums1_sorted[i])
        result = max(result, ksum*nums2_sorted[i])
    return result


nums1 = [1, 3, 3, 2]
nums2 = [2, 1, 3, 4]
k = 3
print(maxScore(nums1, nums2, k))
