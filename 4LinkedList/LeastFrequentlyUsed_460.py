class LFUCache:

    def __init__(self, capacity=2):
        self.map = {}
        self.count = {}
        self.capacity = capacity
        self.min_freq = 0
        self.freq_map = {}

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1

        freq = self.count[key]
        self.count[key] += 1
        self.freq_map[freq].remove(key)
        if not self.freq_map[freq]:
            del self.freq_map[freq]
            if self.min_freq == freq:
                self.min_freq += 1
        self.freq_map.setdefault(freq+1, []).append(key)
        return self.map[key]

    def put(self, key: int, value: int):
        if key in self.map:
            self.map[key] = value
            self.get(key)
        else:
            if len(self.map) >= self.capacity:
                evict_key = self.freq_map[self.min_freq].pop(0)
                if not self.freq_map[self.min_freq]:
                    del self.freq_map[self.min_freq]
                del self.map[evict_key]
                del self.count[evict_key]
            self.map[key] = value
            self.count[key] = 1
            self.min_freq = 1
            self.freq_map.setdefault(1, []).append(key)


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

# obj.put(3, 1)
# obj.put(2, 1)
# obj.put(2, 2)
# obj.put(4, 4)
# obj.get(2)
# obj.put(1, 1)
# obj.put(2, 2)
# print(obj.get(1))
# obj.put(3, 3)
# print(obj.get(2))
# obj.put(4, 4)
# print(obj.get(1))
# print(obj.get(3))
# print(obj.get(4))


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
