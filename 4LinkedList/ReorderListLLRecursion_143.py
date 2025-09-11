class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def __init__(self, head=None):
        self.curr = head
        self.head = head

    def append_list(self, data):
        newdata = ListNode(data)
        if self.head is None:
            self.head = newdata
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = newdata

    # Recursive function to reorder the list
    def solve(self, head):
        if not head:
            return
        self.solve(head.next)

        # Store the next node of curr to use after reordering
        temp = self.curr.next

        if temp is None:
            return
        elif head == self.curr:
            head.next = None
            return

        # Reordering by alternating between head and curr
        self.curr.next = head
        if temp == head:
            head.next = None
        else:
            head.next = temp
        self.curr = temp

    def reorderList(self):
        self.curr = self.head
        self.solve(self.head)


def print_list(head):
    while head:
        print(head.val, end=" -> ")
        head = head.next
    print("None")


# # Example usage
# head = ListNode(1)
# head.next = ListNode(2)
# head.next.next = ListNode(3)
# head.next.next.next = ListNode(4)
# head.next.next.next.next = ListNode(5)

# sol = Solution()
# print("Original List:")
# print_list(head)

# # Reorder the linked list
# sol.reorderList(head)

# print("Reordered List:")
# print_list(head)

obj = Solution()
for i in [1, 2, 3, 4]:
    obj.append_list(i)
obj.reorderList()
print_list(obj.head)
