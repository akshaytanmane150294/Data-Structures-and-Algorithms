
import heapq


def getOrder(tasks):
    n = len(tasks)
    values_tasks = []
    for i in range(n):
        start_time = tasks[i][0]
        process_time = tasks[i][1]
        index = i
        values_tasks.append((start_time, process_time, index))

    sorted_tasks = sorted(values_tasks)
    result = []
    curr_time = 0
    idx = 0
    minheap = []
    heapq.heapify(minheap)
    while idx < n or minheap:
        # not minheap = mtlb minHeap me kuch nhi
        if (not minheap and curr_time < sorted_tasks[idx][0]):
            curr_time = sorted_tasks[idx][0]

        while idx < n and sorted_tasks[idx][0] <= curr_time:
            heapq.heappush(
                minheap, (sorted_tasks[idx][1], sorted_tasks[idx][2]))
            idx += 1

        curr_task = heapq.heappop(minheap)
        curr_time += curr_task[0]
        result.append(curr_task[1])
    return result


tasks = [[1, 2], [2, 4], [3, 2], [4, 1]]
print(getOrder(tasks))
