def getOrder(tasks):
    n = len(tasks)
    values_tasks = []
    for i in range(n):
        start_time = tasks[i][0]
        process_time = tasks[i][1]
        index = i
        values_tasks.append((start_time, process_time, index))


tasks = [[1, 2], [2, 4], [3, 2], [4, 1]]
print(getOrder(tasks))
