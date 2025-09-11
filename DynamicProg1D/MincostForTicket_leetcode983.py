def mincostTickets(days, costs):
    n = len(days)

    def solve(i, days, costs, n, dp):
        if i >= n:
            return 0

        if dp[i] != -1:
            return dp[i]

        """ // 1 day pass"""
        cost_1 = costs[0] + solve(i+1, days, costs, n, dp)

        """ // 7 day pass"""
        j = i
        maxDay = days[i]+7
        while (j < n and days[j] < maxDay):
            j += 1
        cost_7 = costs[1] + solve(j, days, costs, n, dp)

        """ // 30 day pass"""
        j = i
        maxDay = days[i] + 30
        while (j < n and days[j] < maxDay):
            j += 1
        cost_30 = costs[2] + solve(j, days, costs, n, dp)

        dp[i] = min(cost_1, cost_7, cost_30)
        return dp[i]

    dp = [-1]*365
    return solve(0, days, costs, n, dp)


days = [1, 4, 6, 7, 8, 20]
costs = [2, 7, 15]
print(mincostTickets(days, costs))
