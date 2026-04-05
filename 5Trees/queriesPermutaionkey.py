from collections import deque
def queryPermutation(queries, m):
    permutation = [i for i in range(1, m+1)]
    n = len(queries)
    i = 0
    ans = []
    while n > 0:
        for idx, val in  enumerate(permutation):
            if queries[i] == val:
                permutation.pop(idx)
                ans.append(idx)
                break
            
        permutation.append(val)
        
        # 1st method to Rotate
        last = permutation[-1]
        for j in range(len(permutation)-1, 0, -1):
            permutation[j] = permutation[j-1]
        permutation[0] = last
        
        # 2nd method to Rotate
        # k = 1
        # k %= m
        # count = 0  # number of elements placed
        # start = 0

        # while count < m:
        #     current = start
        #     prev = permutation[start]

        #     while True:
        #         next_idx = (current + k) % m
        #         permutation[next_idx], prev = prev, permutation[next_idx]
        #         current = next_idx
        #         count += 1

        #         if current == start:
        #             break

        #     start += 1
        
        i += 1
        n -= 1
    return ans
print(queryPermutation([4,1,2,2], 4))