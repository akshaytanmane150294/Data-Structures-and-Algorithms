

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

    def reverseList(self, head):
        if head is None or head.next is None:
            return head
        last = self.reverseList(head.next)
        head.next.next = head
        head.next = None
        return last

    def RotateList(self, k):
        curr = self.head
        count = 0
        while curr:
            count += 1
            curr = curr.next
        print(count)
        curr = self.head
        value = k % count
        prev = None
        while value:
            while curr.next:
                prev = curr
                curr = curr.next
            temp = curr
            curr.next = self.head
            self.head = temp

            prev.next = None
            value -= 1
        return curr

    def print_list(self, node):
        while node:
            print(node.val, end="-->")
            node = node.next
        print("None")


obj = LinkedList()
for val in [1, 2, 3, 4, 5]:
    obj.append(val)
node = obj.RotateList(2)
obj.print_list(node)
