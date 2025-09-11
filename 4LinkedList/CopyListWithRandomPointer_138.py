
class Node:
    def __init__(self, val=0, random=None, next=None):
        self.val = val
        self.next = next
        self.random = random


class LinkedList:
    def __init__(self, head=None) -> None:
        self.head = head

    def append_list(self, data):
        new_node = Node(data[0], data[1])
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next

        last.next = new_node
        return self.head

    def copyListRandomPointer(self):
        curr = self.head
        prev = None
        new_node = None
        # This is copy nodes
        map = {}
        while curr is not None:
            newhead = Node(curr.val)
            # map[curr] = newhead
            if prev is None:
                new_node = newhead
                prev = new_node
            else:
                prev.next = newhead
                prev = newhead
            curr = curr.next
        curr = self.head
        newCurr = new_node
        while curr:
            if curr.random is None:
                newCurr.random = None
            else:
                newCurr.random = curr.random
            curr = curr.next
            newCurr = newCurr.next
        print(new_node)


obj = LinkedList()
for i in [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]:
    obj.append_list(i)
print(obj)
copynode = obj.copyListRandomPointer()
print(copynode)


"""
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        curr = head
        prev = None
        new_node = None
        map = {}
        while curr:
            temp = Node(curr.val)
            map[curr] = temp

            if prev is not None:
                prev.next = temp
            else:
                new_node = temp
            prev = temp
            curr = curr.next
        curr = head
        newCurr = new_node
        while curr:
            if curr.random is None:
                newCurr.random = None
            else:
                newCurr.random = map[curr.random]
            curr = curr.next
            newCurr = newCurr.next
        return new_node
"""
