import heapq


def leastInterval(tasks, n):
    map = {}
    j = len(tasks)
    for i in range(j):
        map[tasks[i]] = map.get(tasks[i], 0)+1
    value_heap = [(-value, key) for key, value in map.items()]
    heapq.heapify(value_heap)
    print(value_heap)
    freq = 0
    time = 0
    while value_heap:
        temp = []
        for i in range(1, n+2):
            if value_heap:
                freq = heapq.heappop(value_heap)
                key, value = freq[0]+1, freq[1]
                temp.append((key, value))

        for f in temp:
            if abs(f[0]) > 0:
                heapq.heappush(value_heap, f)

        if not value_heap:
            time += len(temp)
        else:
            time += n+1
    return time


tasks = ["A", "A", "A", "A", "B", "B", "B"]
n = 2
print(leastInterval(tasks, n))
