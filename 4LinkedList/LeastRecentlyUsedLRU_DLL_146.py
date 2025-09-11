class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None


class LRUCache:
    def __init__(self, capacity=2):
        self.capacity = capacity
        self.map = {}

        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def add_node(self, node):
        node.prev = self.head
        node.next = self.tail

        self.tail.prev = node
        self.tail = node

    def remove_node(self, node):
        prev = node.prev
        next = node.next

        prev.next = next
        next.prev = prev

    def move_to_head(self, node):
        self.remove_node(node)
        self.add_node(node)

    def pop_tail(self):
        res = self.tail.prev
        self.remove_node(res)
        return res

    def get(self, key):
        node = self.map.get(key, None)
        if not node:
            return -1
        self.move_to_head(node)
        return node.val

    def put(self, key, val):
        node = self.map.get(key, None)
        if not node:
            newNode = Node(key, val)
            self.map[key] = newNode
            self.add_node(newNode)

            if len(self.map) > self.capacity:
                tail = self.pop_tail()
                del self.map[tail.key]

        else:
            node.val = val
            self.move_to_head(node)


obj = LRUCache()
print(obj.get(2))
obj.put(2, 6)
print(obj.get(1))
obj.put(1, 5)
obj.put(1, 2)
print(obj.get(1))
print(obj.get(2))
