def solve(n, m, grid):
    group1 = ['A', 'B']
    group2 = ['C', 'D']
    
    result = []
    
    for i in range(n):
        row = []
        for j in range(m):
            
            if (i + j) % 2 == 0:
                # even cell
                for ch in group1:
                    if ch != grid[i][j]:
                        row.append(ch)
                        break
            else:
                # odd cell
                for ch in group2:
                    if ch != grid[i][j]:
                        row.append(ch)
                        break
        
        result.append("".join(row))
    
    return result


# Example
n = 3
m = 4
grid = [
    "AAAA",
    "BBBB",
    "CCDD"
]

ans = solve(n, m, grid)
for r in ans:
    print(r)
