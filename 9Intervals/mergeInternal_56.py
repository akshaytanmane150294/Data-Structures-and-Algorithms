

def mergeInterval(intervals):
    intervals.sort()
    result = [intervals[0]]
    if not intervals:
        return intervals
    else:
        for i in range(1, len(intervals)):
            # Overlapping merge
            if intervals[i][0] < result[-1][1]:
                result[-1][1] = max(intervals[i][1], result[-1][1])
            else:
                result.append(intervals[i])

        return result


intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
# [[1, 3], [2, 6], [8, 10], [15, 18]]
print(mergeInterval(intervals))
