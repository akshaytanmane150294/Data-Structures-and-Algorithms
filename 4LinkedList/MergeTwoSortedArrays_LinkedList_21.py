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

    def mergeSorted(self, second, data):
        head = Node(data)
        curr = head

        list1 = self.head
        list2 = second.head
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


def mergeSortedRecursive(list1, list2):
    if (list1 is None):
        return list2
    if (list2 is None):
        return list1
    if list1.val < list2.val:
        curr = list1
        curr.next = mergeSortedRecursive(list1.next, list2)
    else:
        curr = list2
        curr.next = mergeSortedRecursive(list1, list2.next)
    return curr


# obj = LinkedList()
# obj2 = LinkedList()
# for val in [1, 2, 4]:
#     obj.append(val)
# for val2 in [1, 3, 4]:
#     obj2.append(val2)

# obj3 = LinkedList()
# obj.mergeSorted(obj2, 0)


list1 = Node(1)
list1.next = Node(3)
list1.next.next = Node(5)

# Create list2: 2 -> 4 -> 6
list2 = Node(2)
list2.next = Node(4)
list2.next.next = Node(6)

# Merge the two lists
merged_list = mergeSortedRecursive(list1, list2)
print(merged_list)
