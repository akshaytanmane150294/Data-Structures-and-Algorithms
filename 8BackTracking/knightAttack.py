def two_knights(K):
    # Total number of ways to place 2 knights
    total_ways = (K * K * (K * K - 1)) // 2

    # Number of attacking ways
    if K < 3:
        attacking_ways = 0
    else:
        attacking_ways = 4 * (K - 1) * (K - 2)

    # Non-attacking ways
    return total_ways - attacking_ways


def main():
    N = 8   # size of chessboard
    for K in range(1, N + 1):
        print(two_knights(K), end=" ")
        
if __name__ == "__main__":
    main()
