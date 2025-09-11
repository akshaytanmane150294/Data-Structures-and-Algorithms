
flip_map = {0: 0, 1: 1, 2: 2, 5: 5, 6: 9, 8: 8, 9: 6}


def flip_card(card):
    flipped_str = str(card)[::-1]
    flipped_num = ''
    for digit in flipped_str:
        if int(digit) in flip_map:
            flipped_num += str(flip_map[int(digit)])
        else:
            return -1
    return int(flipped_num)


def canSumUp(cards, s):
    seen = set()
    for card in cards:
        flipped_card = flip_card(card)
        if (s - card) in seen or (flipped_card != -1 and (s - flipped_card) in seen):
            return "YES"

        seen.add(card)
        if flipped_card != -1:
            seen.add(flipped_card)
    return "NO"


n, s = map(int, input().split())
cards = list(map(int, input().split()))
print(canSumUp(cards, s))
