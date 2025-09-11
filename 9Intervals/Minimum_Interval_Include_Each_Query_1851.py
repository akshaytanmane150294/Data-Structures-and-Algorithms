import heapq


def minInterval(intervals, queries):
    intervals.sort()

    sorted_queries = sorted((que, i) for i, que in enumerate(queries))
    minHeap = []
    heapq.heapify(minHeap)
    result, i = [0]*len(queries), 0
    for que, idx in sorted_queries:
        while i < len(intervals) and intervals[i][0] <= que:
            left, right = intervals[i]
            heapq.heappush(minHeap, (right-left+1, right))
            i += 1

        while minHeap and minHeap[0][1] < que:
            heapq.heappop(minHeap)
        result[idx] = minHeap[0][0] if minHeap else -1
    return result


intervals = [[2, 3], [2, 5], [1, 8], [20, 25]]
# [[1, 4], [2, 4], [3, 6], [4, 4]]
queries = [2, 19, 5, 22]
# [2, 3, 4, 5]
print(minInterval(intervals, queries))
