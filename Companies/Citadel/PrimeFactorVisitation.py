def sieve_of_Eratothenes(maxNum):
    spf = list(range(maxNum+1))
    # square root maxNum ka maxNum**0.5
    for i in range(2, int(maxNum**0.5)+1):
        if spf[i] == i:
            for j in range(i*i, maxNum+1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def get_prime_factor(val, spf):
    factor = set()
    while val != 1:
        factor.add(spf[val])
        val //= spf[val]
    return factor


def light_bulbs(states, nums):
    maxnum = max(nums)
    spf = sieve_of_Eratothenes(maxnum)
    for val in nums:
        prime_factor = get_prime_factor(val, spf)
        for factor in prime_factor:
            states[factor - 1] = 1-states[factor-1]
    return states


print(light_bulbs([0, 0, 0, 0, 0, 0, 0, 0], [2, 4, 6]))
