


def adjancymat(vertex, edges):
    adjMat = {i:[] for i in range(vertex)}
    for u, v, w in edges:
        adjMat[u].append((v,w))
        adjMat[v].append((u,w))
        
    for key,val in adjMat.items():
        print(key,val)
    # for i in range(len(adjMat)):
    #     col = []
    #     for j in range(len(adjMat[0])):
    #         # print(adjMat[i][j], end=' ')
    #         col.append(adjMat[i][j])
    #     print(col)
        
    # for col in zip(*adjMat):
    #     print(list(col))

adjancymat(5, [[0,1,3],[0,2,4],[1,2,5],[1,3,6],[2,4,7],[3,4,8]])
# adjancymat(5, [[0,1,3],[0,2,4],[1,2,5],[1,3,6],[2,4,7],[3,4,8]])