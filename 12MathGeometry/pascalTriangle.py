def pascalTriangle(n):
    result = []
    for i in range(n):
        row = [1]
        for j in range(1, i):
            val = result[i-1][j] + result[i-1][j-1]
            row.append(val)
        if i != 0:
            row.append(1)
        result.append(row)

    for newrow in result:
        print(" ".join(str(num) for num in newrow))


n = 6
pascalTriangle(n)
# 1       1
# 2      1 1
# 3     1 2 1
# 4    1 3 3 1
# 5   1 4 6 4 1
# 6 1 5 10 10 5 1
