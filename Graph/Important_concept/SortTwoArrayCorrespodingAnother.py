def maxScore(nums1, nums2, k):
    """Sorting both array desc order me
       but nums2 ke according"""

    # for i in range(len(nums1)):
    #     for j in range(i+1, len(nums1)):
    #         if nums2[i] < nums2[j]:
    #             nums1[i], nums1[j] = nums1[j], nums1[i]
    #             nums2[i], nums2[j] = nums2[j], nums2[i]
    # print(nums1, nums2)

    print("****************")
    # Sorting both array desc order me
    # but nums2 ke according using - Lambda
    result_array = sorted(
        range(len(nums2)), key=lambda i: nums2[i], reverse=True)
    nums1_sorted = [nums1[i] for i in result_array]
    nums2_sorted = [nums2[i] for i in result_array]

    print("Sorted nums1:", nums1_sorted)
    print("Rearranged nums2:", nums2_sorted)


nums1 = [1, 3, 3, 2]
nums2 = [2, 1, 3, 4]
k = 3
print(maxScore(nums1, nums2, k))
