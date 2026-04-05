


# Brute Force
def minPen(string):
    ans = 0
    besttime = 10**9+7
    for j in range(len(string)+1):
        totalpen = string[:j].count('N') + string[j:].count('Y')
        if totalpen < besttime:
            besttime = totalpen
            ans = j
    return ans
print(minPen("YYNY"))

# Greedy / Running Penalty (BEST) 
def minPenGreedy(string):
    pen = string.count('Y')
    best = pen
    for idx, val in enumerate(string):
        if val == 'Y':
            pen -= 1
        else :
            pen += 1
        
        if pen < best:
            best = pen
            ans = idx + 1
    return ans 
print(minPenGreedy("YYNY"))
    
def bestClosingTime(s: str) -> int:
    n = len(s)
    prefixN = [0] * (n + 1)
    suffixY = [0] * (n + 1)
    for i in range(1, n + 1):
        prefixN[i] = prefixN[i - 1]
        if s[i - 1] == 'N':
            prefixN[i] += 1

    for i in range(n - 1, -1, -1):
        suffixY[i] = suffixY[i + 1]
        if s[i] == 'Y':
            suffixY[i] += 1
    best = float('inf')
    ans = 0
    for j in range(n + 1):
        pen = prefixN[j] + suffixY[j]
        if pen < best:
            best = pen
            ans = j
    return ans

