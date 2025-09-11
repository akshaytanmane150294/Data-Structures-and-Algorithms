class LRUCache:
    def __init__(self, capacity=2):
        self.map = {}
        self.capacity = capacity
        self.result = []

    def get(self, key):
        value = self.map.get(key, -1)
        if key in self.result:
            self.result.remove(key)
            self.result.append(key)
        return value

    def put(self, key, value):
        if key in self.map:
            self.map[key] = value
            self.result.remove(key)
            self.result.append(key)
        else:
            if len(self.map) >= self.capacity:
                val = self.result.pop(0)
                del self.map[val]
            self.map[key] = value
            self.result.append(key)


# Your LRUCache object will be instantiated and called as such:
obj = LRUCache()

# obj.put(1, 1)
# obj.put(2, 2)
# print(obj.get(1))
# obj.put(3, 3)
# print(obj.get(2))
# obj.put(4, 4)
# print(obj.get(1))
# print(obj.get(3))
# print(obj.get(4))

# ["put", "put", "get", "put", "get", "put", "get", "get", "get"]
# [[1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]


print(obj.get(2))
obj.put(2, 6)
print(obj.get(1))
obj.put(1, 5)
obj.put(1, 2)
print(obj.get(1))
print(obj.get(2))

# ["get", "put", "get", "put", "put", "get", "get"]
# [[2], [2, 6], [1], [1, 5], [1, 2], [1], [2]]
# [-1,null,-1,null,null,2,6]
