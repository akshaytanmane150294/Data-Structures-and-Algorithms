
# Two Pointer Palindrome i = 0 , j = n-1 Recursive
def longestSubstringRev(string):
    n = len(string)
    i = 0
    j = n-1

    def solve(i, j):
        if (i >= j):
            return True
        if string[i] == string[j]:
            return solve(i+1, j-1)
        else:
            return False
    return solve(i, j)


string = "abba"
print(len(string) if longestSubstringRev(string) else -1)
