

def meetingRoom(intervals):
    intervals.sort()
    result = [intervals[0]]
    count = 0
    if not intervals:
        return False
    else:
        for i in range(1, len(intervals)):
            # Overlapping merge neeting count
            if intervals[i][0] < result[-1][1]:
                count += 1
        return count


intervals = [(0, 30), (5, 10), (15, 20)]
# [[1, 3], [2, 6], [8, 10], [15, 18]]
print(meetingRoom(intervals))
