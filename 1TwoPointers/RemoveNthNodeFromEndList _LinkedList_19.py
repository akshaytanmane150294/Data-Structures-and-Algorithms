
class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        last = self.head

        while last.next:  # Last node tak pohchne ke liye loop chalate hain
            last = last.next
        last.next = new_node
        return new_node

    def removeNthnode(self, n):
        last = self.head
        # Length
        count = 1
        while last.next:  # Last node tak pohchne ke liye loop chalate hain
            last = last.next
            count += 1

        # corner case
        if n == count:
            temp = self.head.next
            del self.head
            return temp

        travel = count-n
        temp = self.head
        prev = None
        while travel:
            prev = temp
            temp = temp.next
            travel -= 1
        prev.next = temp.next
        del temp
        return self.head


obj = LinkedList()
for val in [1, 2, 3, 4, 5]:
    obj.append(val)
obj.removeNthnode(2)
