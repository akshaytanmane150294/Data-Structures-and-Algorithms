def RabinKarpPolyHashing(string):
    primeNumber = 31                # a good prime base for lowercase English letters
    mod = 10**9 + 7       # large prime modulus to avoid overflow
    hash_value = 0
    power = 1             # p^0 = 1 initially

    for i in range(len(string)):
        # Map 'a' → 1, 'b' → 2, ..., 'z' → 26
        char_value = ord(string[i]) - ord('a') + 1
        hash_value = (hash_value + char_value * power) % mod
        power = (power * primeNumber) % mod

    return hash_value
print(RabinKarpPolyHashing("abc"))