def matrixToEdges(matrix):
    edges = []
    rows, cols = len(matrix), len(matrix[0])
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] == 1:
                edges.append([i, j])
    return edges


print(matrixToEdges(

    [
        [0, 1, 0, 1],
        [1, 0, 1, 0],
        [0, 1, 0, 1],
        [1, 0, 1, 0]
    ]
))
