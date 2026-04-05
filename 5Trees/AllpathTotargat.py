
def solve(hsh, idx, ans, output):
    if idx == len(hsh)-1:
        output.append(ans.copy())
        return
    
    for node in hsh[idx]:
        ans.append(node)
        solve(hsh, node, ans, output)
        ans.pop()
    return output    
def allpathtotarget(graph):
    # hsh = {i:[] for i in range(len(graph))}
    # for i in range(len(graph)):
    #     hsh[i] = graph[i]
    ans = [0]
    output = []
    return solve(graph, 0, ans, output)
print(allpathtotarget([[1,2],[3],[3],[]]))