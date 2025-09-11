
import heapq


def weightStone(stone):
    # Using heapq and storing negative values lets us treat stones as a max-heap.
    stone = [-i for i in stone]
    heapq.heapify(stone)
    while len(stone) > 1:
        # Pop the two largest elements
        y = -heapq.heappop(stone)
        x = -heapq.heappop(stone)
        if x != y:
            # Push the difference back onto the heap if they don't smash each other completely
            heapq.heappush(stone, -(y-x))
    return -stone[0] if stone else 0


stone = [4, 6, 4, 10]
print(weightStone(stone))
