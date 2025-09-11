
import collections
import heapq


def PathMaximumProbability(n, edges, succProb, start, end):
    adj = collections.defaultdict(list)
    for i in range(len(edges)):
        src, dst = edges[i]
        adj[src].append([dst, succProb[i]])
        adj[dst].append([src, succProb[i]])

    visit = set()
    maxheap = [(-1, start)]
    while maxheap:
        prob, curnode = heapq.heappop(maxheap)
        visit.add(curnode)
        if curnode == end:
            return prob*-1
        for neighbor, edgeprob in adj[curnode]:
            if neighbor not in visit:
                heapq.heappush(maxheap, (prob*edgeprob, neighbor))
    return 0


n = 3
edges = [[0, 1], [1, 2], [0, 2]]
succProb = [0.5, 0.5, 0.2]
start = 0
end = 2
print(PathMaximumProbability(n, edges, succProb, start, end))
