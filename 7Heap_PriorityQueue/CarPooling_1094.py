
import heapq


def carPooling(trips, capacity):
    # lastDroploc = 0
    # for trip in trips:
    #     lastDroploc = max(lastDroploc, trip[2])

    # firstpickLoc = float('inf')
    # for trip in trips:
    #     firstpickLoc = min(firstpickLoc, trip[1])

    # highway = [0] * (lastDroploc+1)
    # for trip in trips:
    #     highway[trip[1]] += trip[0]
    #     highway[trip[2]] -= trip[0]

    # for i in range(firstpickLoc, len(highway)):
    #     highway[i] += highway[i-1]
    #     if highway[i] > capacity:
    #         return False
    # return True

    result = sorted(trips, key=lambda t: t[1])
    minHeap = []
    currPass = 0
    for t in result:
        passenger, start, end = t
        while minHeap and minHeap[0][0] <= start:
            currPass -= minHeap[0][1]
            heapq.heappop(minHeap)

        currPass += passenger
        if currPass > capacity:
            return False
        heapq.heappush(minHeap, [end, passenger])
    return True


trips = [[2, 1, 5], [3, 3, 7]]
# trips = [[3, 5], [1, 2], [4, 3]]
capacity = 4
print(carPooling(trips, capacity))
