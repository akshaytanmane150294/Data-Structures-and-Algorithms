class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.curr = head
        self.head = head

    def append_list(self, data):
        newData = Node(data)
        if self.head is None:
            self.head = newData
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = newData

    def reverseLLRecu(self, head):
        if head is None or head.next is None:
            return head
        copy = self.reverseLLRecu(head.next)
        head.next.next = head
        head.next = None
        return copy

    def middleFind(self):
        slow = self.head
        fast = self.head
        while fast and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        second_half = self.reverseLLRecu(slow)
        self.curr = self.head
        maxCount = 0

        while second_half is not None:
            maxCount = max(maxCount, self.curr.val + second_half.val)
            self.curr = self.curr.next
            second_half = second_half.next
        return maxCount


obj = LinkedList()
for i in [5, 4, 2, 1]:
    obj.append_list(i)
print(obj.middleFind())
