def solve(s1, s2, n, m, best):
    
    if n == 0 or m == 0:
        return ''
    
    if s1[n-1] == s2[m-1]:  # match mila ✅
        return solve(s1, s2, n-1, m-1, s1[n-1] + best)

                            # mismatch ❌ → dono paths check (continuous reset hoga)
    else:
        if s1[n-1] > s2[m-1]:
            return max(best, solve(s1, s2, n-1, m, ""))
        else:
            return max(best, solve(s1, s2, n, m-1, ""))
        
def LCS_printing(s1, s2):
    n = len(s1)
    m = len(s2)
    # best = [''] # Mutable container for string 
    return solve(s1, s2, n, m, "")

print(LCS_printing("ABCDGH", "ACDGHR"))
