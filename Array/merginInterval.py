def mergeInterval(intervals):
    if not intervals:
        return []
    merge = []
    intervals.sort()
    merge.append(intervals[0])
    for current in intervals[1:]:
        prev = merge[-1]
        if current[0] <= prev[1]:
            prev[1] = max(prev[1],current[1])
        else:
            merge.append(current)
    return merge
print(mergeInterval([[1, 3], [2, 6], [8, 10], [9, 11]]))