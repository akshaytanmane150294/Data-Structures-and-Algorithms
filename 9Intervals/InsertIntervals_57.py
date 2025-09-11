def insert(intervals, newInterval):
    result = []
    n = len(intervals)
    i = 0
    if not intervals:
        result.append(newInterval)
    else:
        while i < n:
            if intervals[i][1] < newInterval[0]:
                result.append(intervals[i])
            elif intervals[i][0] > newInterval[1]:
                break
            else:
                # Overlapping Merge
                newInterval[0] = min(newInterval[0], intervals[i][0])
                newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1
        result.append(newInterval)
        # Remaining list added
        while i < n:
            result.append(intervals[i])
            i += 1
    return result


intervals = [[1, 5]]
# """[[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]]"""
newInterval = [2, 3]
# [4, 8]
print(insert(intervals, newInterval))
