class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def appendList(self, data):
        new_data = Node(data)
        if self.head in None:
            self.head = new_data
        last = self.head

        while last.next:
            last = last.next
        last.next = new_data

    def mergeLinkedList(self, nums2, data):
        head = Node(data)
        curr = head
        list1 = self.head
        list2 = nums2.head
        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        if list1 is not None:
            curr.next = list1
        if list2 is not None:
            curr.next = list2
        return head.next


obj1 = LinkedList()
for i in [1, 2, 4]:
    obj1.appendList(i)
obj2 = LinkedList()
for i in [1, 3, 4]:
    obj2.appendList(i)

obj1.mergeLinkedList(obj2, 0)
