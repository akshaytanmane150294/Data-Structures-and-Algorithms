import heapq


def assignTasks(servers, tasks):
    # two min heap ka use krenge available and unavailable
    # available = (weight,index)
    # unavailable = (TimeSErverbecomeFree,weight,index)
    result = [0] * len(tasks)
    available = [(servers[i], i) for i in range(len(servers))]
    heapq.heapify(available)
    unavail = []
    t = 0
    for i in range(len(tasks)):
        t = max(t, i)

        if len(available) == 0:
            t = unavail[0][0]

        while unavail and t >= unavail[0][0]:
            timefree, weight, index = heapq.heappop(unavail)
            heapq.heappush(available, (weight, index))

        weight, index = heapq.heappop(available)
        heapq.heappush(unavail, (t+tasks[i], weight, index))
        result[i] = index
    return result


servers = [3, 3, 2]
tasks = [1, 2, 3, 2, 1, 2]
print(assignTasks(servers, tasks))
