class Node:
    def __init__(self, data=0, next=None) -> None:
        self.data = data
        self.next = next


class CircularQueue:
    def __init__(self, front=None, rear=None) -> None:
        self.front = front
        self.rear = rear

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        newnode = Node(data)
        if self.is_empty():
            self.front = newnode
            self.rear = newnode
            self.rear.next = self.front  # Circular Maintain
        else:
            self.rear.next = newnode
            self.rear = newnode
            self.rear.next = self.front  # Circular Maintain

    def dequeue(self):
        if self.is_empty():
            print("Queue is Empty")
            return None

        if self.front == self.rear:
            value = self.front.data
            self.front = None
            self.rear = None
        else:
            value = self.front.data
            self.front = self.front.next
            self.rear.next = self.front  # Circular Maintain
        return value

    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        curr = self.front
        elements = []
        while curr:
            elements.append(curr.data)
            print(curr.data, end="-->")
            curr = curr.next
            if curr == self.front:
                break

    def peak(self):
        if self.is_empty():
            print("Queue is Empty")
            return None
        return self.front.data


queue = CircularQueue()

# Enqueue elements
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
queue.enqueue(40)

# Display the queue
queue.display()

# Dequeue elements
print("Dequeued:", queue.dequeue())
print("Dequeued:", queue.dequeue())

# Display the queue after dequeuing
queue.display()

# Enqueue more elements
queue.enqueue(50)
queue.enqueue(60)

# Display the updated queue
queue.display()

# Peek the front element
print("Front element:", queue.peak())
