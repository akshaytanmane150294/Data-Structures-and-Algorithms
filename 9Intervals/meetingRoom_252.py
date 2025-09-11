

def meetingRoom(intervals):
    intervals.sort()
    result = [intervals[0]]
    if not intervals:
        return False
    else:
        for i in range(1, len(intervals)):
            # Overlapping merge
            if intervals[i][0] < result[-1][1]:
                return False
        return True


intervals = [(5, 8), (9, 15)]
# [[1, 3], [2, 6], [8, 10], [15, 18]]
print(meetingRoom(intervals))
