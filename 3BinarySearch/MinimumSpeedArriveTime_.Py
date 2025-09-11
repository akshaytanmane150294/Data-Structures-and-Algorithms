import math


def minSpeedOnTime(dist, hour):
    n = len(dist)
    left = 1
    right = 10000000
    result = -1

    def is_valid(dist, hour, mid):
        total_time = 0
        for i in range(n - 1):
            # Round up the travel time for all trains except the last one
            total_time += math.ceil(dist[i] / mid)
        # Add the exact time for the last train (no rounding)
        total_time += dist[n - 1] / mid
        return total_time <= hour

    while left <= right:
        mid = left + (right-left)//2
        if is_valid(dist, hour, mid) == True:
            result = mid
            right = mid-1
        else:
            left = mid+1
    return result


dist = [1, 3, 2]
hour = 6
# dist = [1, 3, 2]
# hour = 2.7
print(minSpeedOnTime(dist, hour))
