
import heapq


def swimRisingWater(grid):
    n = len(grid)
    directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
    minheap = [[grid[0][0], 0, 0]]
    visit = set()
    while minheap:
        weight, r, c = heapq.heappop(minheap)
        if (r, c) in visit:
            continue
        visit.add((r, c))
        if r == n-1 and c == n-1:
            return weight

        for dr, dc in directions:
            neir, neic = dr+r, dc+c

            if neir < 0 or neic < 0 or neir == n or neic == n or (neir, neic) in visit:
                continue

            heapq.heappush(
                minheap, [max(weight, grid[neir][neic]), neir, neic])


grid = [[0, 1, 2, 3, 4],
        [24, 23, 22, 21, 5],
        [12, 13, 14, 15, 16],
        [11, 17, 18, 19, 20],
        [10, 9, 8, 7, 6]]
print(swimRisingWater(grid))
