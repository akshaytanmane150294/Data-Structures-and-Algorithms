class MyCircularQueue:

    def __init__(self, k: int):
        self.k = k
        self.arr = [0]*k
        self.front = -1
        self.rear = -1
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False

        if self.size == 0:
            self.front = 0
        self.rear += 1
        self.rear = self.rear % len(self.arr)
        self.arr[self.rear] = value
        self.size += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self.front += 1
        self.front = self.front % len(self.arr)
        self.size -= 1
        if self.size == 0:
            self.front = -1
            self.rear = -1
        return True

    def Front(self) -> int:
        if self.size == 0:
            return -1
        else:
            return self.arr[self.front]

    def Rear(self) -> int:
        if self.size == 0:
            return -1
        else:
            return self.arr[self.rear]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == len(self.arr)


obj = MyCircularQueue(3)
print(obj.enQueue(1))
print(obj.enQueue(2))
print(obj.enQueue(3))
print(obj.enQueue(4))
print(obj.Rear())
print(obj.isFull())
print(obj.deQueue())
print(obj.enQueue(4))
print(obj.Rear())
