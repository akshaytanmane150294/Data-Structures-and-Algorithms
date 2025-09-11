
import heapq


class SeatManager:
    def __init__(self, n: int):
        self.arr = [i for i in range(self.n+1)]
        heapq.heapify(self.arr)

    def reserve(self) -> int:
        return heapq.heappop(self.arr)

    def unreserve(self, seatNumber):
        heapq.heappush(self.arr, seatNumber)


obj = SeatManager(5)
print(obj.reserve())
print(obj.reserve())
print(obj.unreserve(2))
print(obj.reserve())
print(obj.reserve())
print(obj.reserve())
print(obj.reserve())
print(obj.unreserve(5))
