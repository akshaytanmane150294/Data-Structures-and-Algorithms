def RobbinKarpStringMatching(text, pat):
    mod = 100000009
    primeNum = 31
    n = len(text)
    m = len(pat)

    if m > n:
        return []

    # 🔧 Normalize to lowercase
    text = text.lower()
    pat = pat.lower()

    # Precompute prime powers
    power_prime = [1] * m
    for i in range(1, m):
        power_prime[i] = (power_prime[i - 1] * primeNum) % mod

    # Compute hash of pattern
    pattern_hash = 0
    for i in range(m):
        charvalue = ord(pat[i]) - ord('a') + 1
        pattern_hash = (pattern_hash + charvalue * power_prime[i]) % mod

    # Compute initial hash of first window in text
    current_hash = 0
    for i in range(m):
        charvalue = ord(text[i]) - ord('a') + 1
        current_hash = (current_hash + charvalue * power_prime[i]) % mod

    result = []

    # Rolling hash over the text
    for i in range(n - m + 1):
        if current_hash == pattern_hash:
            if text[i:i + m] == pat:
                result.append(i)

        if i < n - m:
            old_char = ord(text[i]) - ord('a') + 1
            new_char = ord(text[i + m]) - ord('a') + 1

            current_hash = (current_hash - old_char + mod) % mod
            current_hash = (current_hash * pow(primeNum, mod - 2, mod)) % mod
            current_hash = (current_hash + new_char * power_prime[m - 1]) % mod

    return result
print(RobbinKarpStringMatching("ababcabcabababd", 'abc'))