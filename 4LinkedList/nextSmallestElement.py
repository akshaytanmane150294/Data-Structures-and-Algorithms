

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def append(self, data):
        new_data = Node(data)
        if self.head is None:
            self.head = new_data
            return

        last = self.head
        while last.next:
            last = last.next
        last.next = new_data
        return new_data

    def next_smaller_value(self, list):
        curr = self.head
        arr = []
        while curr:
            arr.append(curr.val)
            curr = curr.next
        n = len(list)
        hsh = [0]*n
        stk = []
        for i in range(n-1, -1, -1):
            while stk and list[stk[-1]] >= list[i]:
                stk.pop()
            if not stk:
                hsh[i] = -1
            else:
                hsh[i] = list[stk[-1]]
            stk.append(i)

        dummy = Node(0)
        prev = dummy
        for i in range(n):
            if prev:
                prev.next = Node(hsh[i])
                prev = prev.next
        prev.next = None
        return dummy.next

# 2 nd approach


def next_smaller_value(self, head):
       if not head:
            return head
        stack = []
        curr = head
        while curr:
            while stack and stack[-1].val > curr.val:
                stack[-1].val = curr.val
                stack.pop()
            stack.append(curr)
            curr = curr.next
        while stack:
            stack[-1].val = -1
            stack.pop()
        return head
    
obj = LinkedList()
list = [19, 18, 16, 12, 8, 8]
for i in list:
    obj.append(i)
obj.next_smaller_value(list)
