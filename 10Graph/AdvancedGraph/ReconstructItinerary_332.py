import collections
import heapq


def ReconstructItinerary(tickets):
    adj = collections.defaultdict(list)

    for src, dst in tickets:
        heapq.heappush(adj[src], dst)

    res = []

    def dfs(node):
        while adj[node]:
            nextdst = heapq.heappop(adj[node])
            dfs(nextdst)
        res.append(node)
    dfs("JFK")
    return res[::-1]


tickets = [["JFK", "SFO"], ["JFK", "ATL"], [
    "SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]]
print(ReconstructItinerary(tickets))
