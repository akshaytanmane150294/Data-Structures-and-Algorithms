class TimeMap:
    def __init__(self):
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.map:
            self.map[key] = []
        self.map[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        values = self.map.get(key, [])
        left = 0
        right = len(values)-1

        while left <= right:
            mid = left + (right-left)//2
            if values[mid][1] <= timestamp:
                res = values[mid][0]
                left = mid + 1
            else:
                right = mid-1
        return res


# obj = TimeMap()
# obj.set(key, value, timestamp)
# param_2 = obj.get(key, timestamp)

time_map = TimeMap()
time_map.set("foo", "bar", 1)          # set("foo", "bar", 1)
print(time_map.get("foo", 1))           # get("foo", 1) => "bar"
# get("foo", 3) => "bar" (as 1 is the closest timestamp <= 3)
print(time_map.get("foo", 3))

time_map.set("foo", "bar2", 4)          # set("foo", "bar2", 4)
print(time_map.get("foo", 4))           # get("foo", 4) => "bar2"
print(time_map.get("foo", 5))
