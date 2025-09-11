
import heapq


def maxPerformanceTeam(n, speed, effi, k):
    # result = sorted(range(len(effi)), key=lambda i: effi[i])
    # speed_new = [speed[i] for i in result]
    # effi_new = [effi[i] for i in result]

    # Step 1: Sort engineers by efficiency in descending order
    new_result = sorted(zip(efficiency, speed), reverse=True)
    output = []
    sum, maxcount = 0, 0
    for key, value in new_result:
        heapq.heappush(output, value)
        sum += value
        if len(output) > k:
            sum -= heapq.heappop(output)
        maxcount = max(maxcount, sum*abs(key))
    return maxcount % 1000000007


# n = 6
# speed = [2, 10, 3, 1, 5, 8]
# efficiency = [5, 4, 3, 9, 7, 2]
k = 2
n = 6
speed = [2, 10, 3, 1, 5, 8]
efficiency = [5, 4, 3, 9, 7, 2]
# k = 3
print(maxPerformanceTeam(n, speed, efficiency, k))
