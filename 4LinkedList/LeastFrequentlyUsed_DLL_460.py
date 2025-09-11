
class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
        self.freq = 1


class DoublyLinkedList:
    def __init__(self) -> None:
        self.head = Node(None, None)
        self.tail = Node(None, None)

        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def add_node(self, node):
        """
        Add a node to the end (right before the tail).
        """
        node.next = self.tail
        node.prev = self.tail.prev

        self.tail.prev.next = node
        self.tail.prev = node

        self.size += 1

    def remove(self, node):
        prev = node.prev
        next = node.next

        prev.next = next
        next.prev = prev
        # node.prev.next = node.next
        # node.next.prev = node.prev

    def pop(self):
        """
        Remove and return the node at the front (right after the head).
        """
        if self.size == 0:
            return None
        node = self.head.next
        self.remove(node)
        return node


class LFUCache:
    def __init__(self, capacity=2):
        self.capacity = capacity
        self.map = {}
        self.freq_map = {}
        self.min_freq = 0
        self.size = 0

    def update(self, node):
        freq = node.freq
        self.freq_map[freq].remove(node)
        if self.freq_map[freq].size == 0 and freq == self.min_freq:
            self.min_freq += 1

        node.freq += 1
        freq = node.freq
        if freq not in self.freq_map:
            self.freq_map[freq] = DoublyLinkedList()
        self.freq_map[freq].add_node(node)

    def get(self, key):
        if key not in self.map:
            return -1
        node = self.map[key]
        self.update(node)
        return node.val

    def put(self, key, value):
        if key in self.map:
            node = self.map[key]
            node.val = value
            self.update(node)
        else:
            if self.size == self.capacity:
                evict_key = self.freq_map[self.min_freq].pop()
                del self.map[evict_key.key]
                self.size -= 1

            new_node = Node(key, value)
            self.map[key] = new_node
            if 1 not in self.freq_map:
                self.freq_map[1] = DoublyLinkedList()
            self.freq_map[1].add_node(new_node)
            self.min_freq = 1
            self.size += 1


obj = LFUCache()
obj.put(1, 1)
obj.put(2, 2)
print(obj.get(1))
obj.put(3, 3)
print(obj.get(2))
print(obj.get(3))
obj.put(4, 4)
print(obj.get(1))
print(obj.get(3))
print(obj.get(4))
