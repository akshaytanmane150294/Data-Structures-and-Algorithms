

def solve(days, costs, n, i, memo):
    if i >= n:
        return 0
    
    if i in memo:
        return memo[i]
    
    # 1 days pass
    j = i 
    maxday = days[i] + 1
    while j < n and days[j] < maxday:
        j += 1
    cost1 = costs[0] + solve(days, costs, n, j, memo)
    
    # 7 days pass
    j = i 
    maxday = days[i] + 7
    while j < n and days[j] < maxday:
        j += 1
    cost7 = costs[1] + solve(days, costs, n, j, memo)
    
    # 30 days pass
    j = i 
    maxday = days[i] + 30
    while j < n and days[j] < maxday:
        j += 1
    cost30 = costs[2] + solve(days, costs, n, j, memo)
    
    memo[i] = min(cost1,cost7,cost30)
    return memo[i]
    
        
def minCostticket(days,costs):
    n = len(days)
    memo  = {}
    return solve(days, costs, n, 0, memo)

print(minCostticket([1,4,6,7,8,20],[2,7,15]))