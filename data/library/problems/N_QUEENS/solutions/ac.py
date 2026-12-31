# The attacked columns of the next row are kept as bits.
n = int(input())
full = (1 << n) - 1


def place(columns, left, right):
    if columns == full:
        return 1
    ways = 0
    free = full & ~(columns | left | right)
    while free:
        bit = free & -free
        free ^= bit
        ways += place(columns | bit, (left | bit) << 1, (right | bit) >> 1)
    return ways


print(place(0, 0, 0))
