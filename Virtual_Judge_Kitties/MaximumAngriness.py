

def maxiAngriness(n, k):

    maxSwap = n//2
    if k > maxSwap:
        k = maxSwap
    result = 2*n-(4*k-1)
    return result


maxiAngriness(8, 2)
