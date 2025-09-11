def kLargestNumbers(k, nums):
    lst = []
    n = len(nums)
    for i in range(k):
        lst.append(nums[i])
        
    sorted_priority_queue = sorted(lst)
    for i in range(k,n):
        if nums[i] > sorted_priority_queue[0]:
            sorted_priority_queue.pop(0)
            sorted_priority_queue.append(nums[i])
            sorted_priority_queue.sort()
    return sorted_priority_queue
print(kLargestNumbers(5, [8, 3, 10, 4, 11, 2, 7, 6, 14, 1]))
