

def generate_sequence(n, m, a, c, x0):
    sequence = []
    x = x0
    for _ in range(n):
        x = (a * x + c) % m
        sequence.append(x)
    return sequence


def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = left + (right-left)//2
        if arr[mid] == target:
            return True
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return False


def count_found_value(sequence):
    found_count = 0
    for value in sequence:
        if binary_search(sequence, value):
            found_count += 1
    return found_count


n, m, a, c, x0 = map(int, input().split())
sequence = generate_sequence(n, m, a, c, x0)
found_value_count = count_found_value(sequence)
print(found_value_count)
