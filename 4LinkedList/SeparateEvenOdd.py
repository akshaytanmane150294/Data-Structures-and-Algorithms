class Node:
    def __init__(self, val=0, next=None):
        self.node = val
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

    def rearrange(self, head):
        if not head or not head.next:
            return head
        evenNodes = []
        oddNodes = []
        current = head
        while current:
            nxt = current.next
            current.next = None
            if current.val % 2 == 0:
                evenNodes.append(current)
            else:
                oddNodes.append(current)
            current = nxt
        newHead = None
        tail = None

        def append_nodes(nodes, newHead, tail):
            for node in nodes:
                if newHead is None:
                    newHead = node
                    tail = node
                else:
                    tail.next = node
                    tail = node
            return newHead, tail
        newHead, tail = append_nodes(evenNodes, newHead, tail)
        newHead, tail = append_nodes(oddNodes, newHead, tail)
        return newHead

    def reArrange(self, head):
        oddDummy = Node(0)
        evenDummy = Node(0)
        evenTail = evenDummy
        oddTail = oddDummy
        current = self.head
        while current:
            if current.val % 2 == 0:
                evenTail.next = current
                evenTail = evenTail.next
            else:
                oddTail.next = current
                oddTail = oddTail.next
            current = current.next

            evenTail.next = oddDummy.next
            oddTail.next = None
        return evenDummy.next if evenDummy.next else oddDummy.next


obj = LinkedList()
arr = [1, 7, 6, 8]
for i in arr:
    obj.append(i)
print(obj.separate())
