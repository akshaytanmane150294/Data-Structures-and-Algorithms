edges = [('A', 'B', 1), ('A', 'C', 3), ('B', 'C', 1), ('B', 'D', 6),
         ('C', 'D', 5), ('C', 'E', 4), ('D', 'E', 2),('F','D',5)]


edges = sorted(edges, key=lambda edge: edge[2])
print(edges)
