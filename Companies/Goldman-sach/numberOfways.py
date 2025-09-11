def numberOfWays(queries):
    result = []
    for query in queries:
        rows, columns = query
        min_dim = min(rows, columns)
        total_ways = 0
        for a in range(1, min_dim + 1):
            total_ways += (rows - a + 1) * (columns - a + 1)
        result.append(total_ways)
    return result


# Example usage:
queries = [[5, 3], [6, 4], [2, 2]]  # Example input
print(numberOfWays(queries))
