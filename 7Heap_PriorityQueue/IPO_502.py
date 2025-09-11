
import heapq


def findMaximizedCapital(k, w, profits, capital):
    n = len(profits)
    result = sorted(zip(capital, profits))
    print(result)
    heap = []
    i = 0
    heapq.heapify(heap)
    while k:
        while (i < n and result[i][0] <= w):
            heapq.heappush(heap, -result[i][1])
            i += 1
        w += abs(heapq.heappop(heap))
        k -= 1
    return w


k = 2
w = 0
profits = [1, 2, 3]
capital = [0, 1, 1]
print(findMaximizedCapital(k, w, profits, capital))
