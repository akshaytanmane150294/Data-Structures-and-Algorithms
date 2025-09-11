

class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def appendList(self, data):
        new_data = Node(data)
        if self.head is None:
            self.head = new_data
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_data

    def interSectionLinkedList(self, list3):
        list1 = self.head
        list2 = list3.head
        count1 = 1
        while list1.next:
            count1 += 1
            list1 = list1.next

        count2 = 1
        while list2.next:
            count2 += 1
            list2 = list2.next

        diff = abs(count1 - count2)

        if count1 > count2:
            while diff:
                self.head = self.head.next
                diff -= 1
        else:
            while diff:
                list3.head = list3.head.next
                diff -= 1
        list1 = self.head
        list2 = list3.head
        while list1 and list2:
            if id(list1) == id(list2):
                return list1.val
            list1 = list1.next
            list2 = list2.next
        return False

    def print_list(self, node):
        print(node, id(node))


obj = LinkedList()
for i in [4, 1, 8, 4, 5]:
    obj.appendList(i)

obj2 = LinkedList()
for i in [5, 6, 1, 8, 4, 5]:
    obj2.appendList(i)

node = obj.interSectionLinkedList(obj2)
obj.print_list(node)
