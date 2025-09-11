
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

    def palindrome(self):
        # Concept of Reverse of LinkedList
        def reverseLL(node):
            curr = node
            prev = None
            while curr is not None:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            return prev

        # Concept of Middle of LinkedList using slow and fast Pointer
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second_half = reverseLL(slow)
        first_half = self.head
        second_half_copy = second_half

        while second_half:
            if first_half.val != second_half.val:
                return False
            first_half = first_half.next
            second_half = second_half.next
        reverseLL(second_half_copy)
        return True


obj = LinkedList()
for val in [1, 2, 3, 2, 1]:
    obj.append(val)

print(obj.palindrome())
