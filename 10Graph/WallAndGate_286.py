def dfs(row, col, rooms, visited, queue):
    if row < 0 or col < 0 or row >= len(rooms) or col >= len(rooms[0]) or (row, col) in visited or rooms[row][col] == -1:
        return
    visited.append((row, col))
    queue.append([row, col])


def walls_and_gates(rooms):
    m = len(rooms)
    n = len(rooms[0])
    visited = []
    queue = []

    for row in range(m):
        for col in range(n):
            if rooms[row][col] == 0 and rooms[row][col] != -1:
                queue.append([row, col])
                visited.append((row, col))

    count = 0
    while queue:
        for i in range(len(queue)):
            r, c = queue.pop(0)
            rooms[r][c] = count
            found = (dfs(r+1, c, rooms,  visited, queue) or
                     dfs(r-1, c, rooms, visited, queue) or
                     dfs(r, c+1, rooms, visited, queue) or
                     dfs(r, c-1, rooms, visited, queue))
        count += 1
    return rooms


rooms = [['inf', -1, 0, 'inf'],
         ['inf', 'inf', 'inf', -1],
         ['inf', -1, 'inf', -1],
         [0, -1, 'inf', 'inf']]
print(walls_and_gates(rooms))
