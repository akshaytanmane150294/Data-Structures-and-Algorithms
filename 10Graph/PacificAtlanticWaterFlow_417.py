
def dfs(r, c, heights, prevheight, visited):
    if r < 0 or c < 0 or r >= len(heights) or c >= len(heights[0]) or (r, c) in visited or heights[r][c] < prevheight:
        return
    visited.add((r, c))
    dfs(r+1, c, heights, heights[r][c], visited)
    dfs(r-1, c, heights, heights[r][c], visited)
    dfs(r, c+1, heights, heights[r][c], visited)
    dfs(r, c-1, heights, heights[r][c], visited)


def PacificAtlanticWaterFlow(heights):
    rows = len(heights)
    cols = len(heights[0])
    pac, atl = set(), set()

    for c in range(cols):
        dfs(0, c, heights, heights[0][c], pac)  # row -0 col ++++
        dfs(rows - 1, c, heights, heights[rows-1][c], atl)

    for r in range(rows):
        dfs(r, 0, heights, heights[r][0], pac)
        dfs(r, cols-1, heights, heights[r][cols-1], atl)

    res = []
    for r in range(rows):
        for c in range(cols):
            if (r, c) in pac and (r, c) in atl:
                res.append([r, c])
    return res


heights = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [
    2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
print(PacificAtlanticWaterFlow(heights))
