import sys

n, m, *board = sys.stdin.read().split()
n, m = int(n), int(m)
# The first row decides all others. Compute what is left on after the last row, as a linear function.
goal = [int(row, 2) for row in board]
full = (1 << m) - 1


def chase(first, board):
    before, now = 0, first
    for lights in board:
        after = (lights ^ now ^ now << 1 ^ now >> 1 ^ before) & full
        before, now = now, after
    return now


rest = chase(0, goal)
columns = [chase(1 << i, [0] * n) for i in range(m)]
basis, free = {}, 0
for c in columns:
    while c and c.bit_length() in basis:
        c ^= basis[c.bit_length()]
    if c:
        basis[c.bit_length()] = c
    else:
        free += 1
while rest and rest.bit_length() in basis:
    rest ^= basis[rest.bit_length()]
print(0 if rest else 2**free)
