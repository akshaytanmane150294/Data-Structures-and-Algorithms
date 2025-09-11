
from collections import deque
from collections import defaultdict

# Using DFS


def DFS(map, informTime, headID, curr_time, maxTime):
    maxTime[0] = max(maxTime[0], curr_time)
    for employee in map[headID]:
        DFS(map, informTime, employee, curr_time+informTime[headID], maxTime)


def TimeneededPerformEmployee(n, headID, manager, informTime):
    maxTime = [0]
    map = {i: [] for i in range(n)}
    for i in range(len(map)):
        emp_i = i
        manager_i = manager[i]
        if manager_i != -1:
            map[manager_i].append(emp_i)

    # DFS(map, informTime, headID, 0, maxTime)
    BFS(map, informTime, headID, 0, maxTime)
    return maxTime[0]

# Using BFS


def BFS(map, informTime, headID, currtime, maxTime):
    queue = deque()
    queue.append((headID, currtime))
    while queue:
        node = queue.popleft()
        currEmp = node[0]
        currtime = node[1]
        maxTime[0] = max(maxTime[0], currtime)
        for emp in map[currEmp]:
            queue.append((emp, currtime + informTime[currEmp]))


n = 6
headID = 2
manager = [2, 2, -1, 2, 2, 2]
informTime = [0, 0, 1, 0, 0, 0]
print(TimeneededPerformEmployee(n, headID, manager, informTime))
