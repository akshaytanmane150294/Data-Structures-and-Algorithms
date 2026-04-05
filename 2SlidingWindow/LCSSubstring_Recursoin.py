def lc_substring_recursive(s1, s2, n, m, curr):
    if n == 0 or m == 0:
        return curr

    if s1[n-1] == s2[m-1]:  # Match ✅ → chain extend
        return lc_substring_recursive(s1, s2, n-1, m-1, curr + 1)
    else:  # Mismatch ❌ → 3 possibilities check
        return max(
            curr,  # current best
            lc_substring_recursive(s1, s2, n-1, m, 0),  # new chain start from top
            lc_substring_recursive(s1, s2, n, m-1, 0)   # new chain start from left
        )

# Test
s1 = "ABCDGH"
s2 = "ACDGHR"
print(lc_substring_recursive(s1, s2, len(s1), len(s2), 0))
