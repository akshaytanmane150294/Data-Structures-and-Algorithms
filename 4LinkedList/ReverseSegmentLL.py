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

    def reverseLL(self):
        curr = self.head
        prev = None
        while curr is not None:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        self.head = prev

    def recursiveNode(self, node):
        if node is None or node.next is None:
            return node
        valuenode = self.recursiveNode(node.next)
        node.next.next = node
        node.next = None
        return valuenode

    def solve(self):
        nextValue = self.recursiveNode(self.head)
        while nextValue:
            print(nextValue.node, end="-->")
            nextValue = nextValue.next
        print("None")

    def ReverseSegment(self, n, L, R):
        if not self.head or L == R:
            return self.head

        dummy = Node(0, self.head)
        prev = dummy

        for _ in range(L-1):
            prev = prev.next
        curr = prev.next

        for _ in range(R-L):
            temp = curr.next
            curr.next = temp.next
            temp.next = prev.next
            prev.next = temp
        return dummy.next


arr = [1, 2, 3, 4, 5, 6]
obj = LinkedList()
for i in arr:
    obj.append(i)
# obj.solve()
obj.ReverseSegment(6, 3, 6)
