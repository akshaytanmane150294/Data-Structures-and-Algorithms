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

    def hasCycle(self):
        curr = self.head
        result = set()
        while curr:
            if curr.val is result:
                return True
            result.add(curr.val)

            curr = curr.next
        return False

        # Slow and Fast approach
        if head is None and head.next is not None:
            return []

        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                break
        if slow != fast:
            return None

        curr = head
        while curr != slow:         # Ye line jha pe slow and fast pointer match
            curr = curr.next        # hone ke bad curr,slow ek ek step aage chalenge
            slow = slow.next        # or jha pe milenge what pe Cycle Point mil jayega
        return curr
