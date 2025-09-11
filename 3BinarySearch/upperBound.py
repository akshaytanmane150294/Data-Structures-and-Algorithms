
import bisect


def upperBound(matrix, target):
    flattned = [element for row in matrix for element in row]

    index = bisect.bisect_right(flattned, target)
    if index < len(flattned):
        return flattned[index]
    else:
        return None


matrix = [
    [1, 3, 5],
    [7, 9, 11],
    [13, 15, 17]
]
print(upperBound(matrix, 10))
