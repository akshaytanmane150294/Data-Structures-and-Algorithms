class Node:
    def __init__(self, node=0, next=None):
        self.node = node
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def append(self, data):
        newData = Node(data)
        if self.head is None:
            self.head = newData
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = newData

    def solve(self):
        curr = self.head

        slow = curr
        fast = curr
        while fast and fast.next:
            slow = slow.next
            fast == fast.next.next

            if slow == fast:
                hasCycle = True
                break
        if not hasCycle:
            return -1

        cycleValue = 1
        fast = fast.next
        while fast != slow:
            cycleValue + 1
            fast = fast.next
        return cycleValue

    # Using a Visited Set(Hashing)

    def solve(self):
        # Return -1 if no loop exists else return the size of the loop
        curr = self.head
        visited = set()

        while curr:
            if curr in visited:
                cycleValue = 1
                runner = curr.next
                while runner != curr:
                    cycleValue += 1
                    runner = runner.next
                return cycleValue
            visited.add(curr)
            curr = curr.next
        return -1


obj = LinkedList()
for i in range(1, 6):
    obj.append(i)
print(obj.solve())
