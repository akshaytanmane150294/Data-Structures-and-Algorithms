import math
# "Spanning Tree" -A spanning tree ensures that all the vertices
# are reachable from each other
# with the minimal number of edges,
# thereby removing any cycles present in the graph.
"""
Connected:  All vertices in the graph are connected.
Acyclic:   The subgraph does not contain any cycles.
N-1 edges: If the original graph has N vertices, 
            the spanning tree will have N-1 edges.   

"""


def printMst(graph, parent, v):
    print("Edge Weight")
    min_product = 1
    for i in range(1, v):
        print("{} - {}  {}".format(parent[i], i, graph[i][parent[i]]))


def minKey(key, mstSet):
    min = 10000
    min_index = 0
    for k in range(v):
        if (mstSet[k] == False and min > key[k]):
            min = key[k]
            min_index = k
    return min_index


def primMST(graph, logGraph, v):

    parent = [0 for i in range(v)]
    key = [10000 for i in range(v)]
    mstSet = [False for i in range(v)]
    key[0] = 0
    parent[0] = -1

    for count in range(0, v-1):
        u = minKey(key, mstSet)
        print(u)
        mstSet[u] = True
        for j in range(v):
            if logGraph[u][j] > 0 and mstSet[j] == False and key[j] > logGraph[u][j]:
                parent[j] = u
                key[j] = logGraph[u][j]

    printMst(graph, parent, v)


def test(graph, v):

    logGraph = [[0 for _ in range(5)]
                for _ in range(5)]
    print(logGraph
          )

    for i in range(5):
        for j in range(5):
            if (graph[i][j] > 0):
                logGraph[i][j] = math.log(graph[i][j])
            else:
                logGraph[i][j] = 0
    print(logGraph)
    primMST(graph, logGraph, v)


graph = [[0, 2, 0, 6, 0],
         [2, 0, 3, 8, 5],
         [0, 3, 0, 0, 7],
         [6, 8, 0, 0, 9],
         [0, 5, 7, 9, 0], ]
v = 5
test(graph, v)
