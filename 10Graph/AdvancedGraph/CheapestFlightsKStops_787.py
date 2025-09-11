

def CheapestFlightsKStops(n, flights, src, dst, k):
    prices = [float("inf")]*n
    prices[src] = 0
    for i in range(k+1):
        tempPrices = prices.copy()

        for s, d, p in flights:
            if prices[s] == float('inf'):
                continue
            if prices[s] + p < tempPrices[d]:
                tempPrices[d] = prices[s] + p
        prices = tempPrices
    return -1 if prices[dst] == float('inf') else prices[dst]


n = 3
flights = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
src = 0
dst = 2
k = 1
print(CheapestFlightsKStops(n, flights, src, dst, k))
