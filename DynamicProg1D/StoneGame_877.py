

def stoneGame(piles):
    dp = {}

    def dfs(l, r):
        if l > r:
            return 0
        if (l, r) in dp:
            return dp[(l, r)]

        even = True if (r - l) % 2 else False
        left = piles[l] if even else 0
        right = piles[r] if even else 0
        dp[(l, r)] = max(dfs(l+1, r)+left, dfs(l, r-1)+right)
        return dp[(l, r)]
    return dfs(0, len(piles)-1) > (sum(piles))//2


print(stoneGame([3, 7, 2, 3]))

# 2nd approach way Top-Down DP


def StoneGame(piles):
    memo = {}

    def dfsTake(left, right):
        if (left, right) in memo:
            return memo[(left, right)]

        if left == right:
            return piles[left]

        takeFirst_pile = piles[left] - dfsTake(left+1, right)
        takelast_spile = piles[right] - dfsTake(left, right-1)
        memo[(left, right)] = max(takeFirst_pile, takelast_spile)
        return memo[(left, right)]
    return dfsTake(0, len(piles)-1) > 0
