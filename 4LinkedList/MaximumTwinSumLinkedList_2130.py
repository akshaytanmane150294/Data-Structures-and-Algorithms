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

    # def solve(self, head, maxCount):
    #     if head is None:
    #         return
    #     self.solve(head.next, maxCount)

    #     temp = self.curr.next
    #     if temp is None:
    #         return
    #     elif self.curr == head:
    #         head.next = None
    #         return

    #     maxCount = max(maxCount, self.curr.val+head.val)
    #     self.curr.next = head
    #     if temp == head:
    #         return
    #     else:
    #         maxCount = max(maxCount, head.val+temp.val)
    #         head.next = temp

    #     self.curr = temp
    #     maxCount = max(maxCount, head.val+temp.val)

    # def reorderList(self):
    #     self.curr = self.head
    #     maxCount = 0
    #     self.solve(self.head, maxCount)

    def MaximumTwinsumLL(self):
        stack = []
        self.curr = self.head
        count = 0
        while self.curr:
            count += 1
            stack.append(self.curr.val)
            self.curr = self.curr.next
        maxCount = 0
        halfValue = count//2
        while halfValue:
            curr1 = self.head
            self.head = self.head.next
            val = stack.pop()
            maxCount = max(maxCount, val+curr1.val)
            halfValue -= 1
        return maxCount


obj = LinkedList()
for i in [1, 2, 3, 4]:
    obj.append_list(i)
obj.MaximumTwinsumLL()
