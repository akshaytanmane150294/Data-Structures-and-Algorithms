

def beauifulArragement(n):
    def backTracking(idx, visited):
        if idx > n:
            return 1
        count = 0
        for i in range(1, n+1):
            if not visited[i] and (i % idx == 0 or idx % i == 0):
                visited[i] = True
                count += backTracking(idx+1, visited)
                visited[i] = False
        return count

    visited = [False]*(n+1)
    return backTracking(1, visited)


print(beauifulArragement(6))
