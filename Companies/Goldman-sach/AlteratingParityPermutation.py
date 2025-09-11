from itertools import permutations


def has_alternating_parity(seq):
    for i in range(len(seq) - 1):
        if (seq[i] % 2 == seq[i + 1] % 2):  # Check if both numbers have the same parity
            return False
    return True


def find_alternating_parity_permutations(n):
    nums = list(range(1, n + 1))
    all_perms = permutations(nums)
    result = []

    for perm in all_perms:
        if has_alternating_parity(perm):
            result.append(perm)

    # Convert tuples to lists and sort
    result = sorted([list(perm) for perm in result])

    return result


# Example usage
n = 4
alternating_parity_permutations = find_alternating_parity_permutations(n)
for perm in alternating_parity_permutations:
    print(perm)
