import sys

board = [int(c) for c in "".join(sys.stdin.read().split()).replace(".", "0")]
# Bit d is set if the digit d is still free in this row, column or box.
rows, columns, boxes = ([0b1111111110] * 9 for _ in range(3))
empty = []


def switch(i, digit):
    y, x = divmod(i, 9)
    for group, k in ((rows, y), (columns, x), (boxes, y // 3 * 3 + x // 3)):
        group[k] ^= digit


for i, d in enumerate(board):
    if d:
        switch(i, 1 << d)
    else:
        empty.append((i, i // 9, i % 9, i // 27 * 3 + i % 9 // 3))


def solve():
    if not empty:
        return True
    fewest = 10
    for place, (_, y, x, b) in enumerate(empty):
        free = rows[y] & columns[x] & boxes[b]
        count = free.bit_count()
        if count < fewest:
            fewest, best, choice = count, place, free
            if count < 2:
                break
    if fewest == 0:
        return False
    empty[best], empty[-1] = empty[-1], empty[best]
    cell = empty.pop()
    while choice:
        digit = choice & -choice
        choice ^= digit
        switch(cell[0], digit)
        board[cell[0]] = digit.bit_length() - 1
        if solve():
            return True
        switch(cell[0], digit)
    empty.append(cell)
    empty[best], empty[-1] = empty[-1], empty[best]
    return False


solve()
for i in range(0, 81, 9):
    print(*board[i : i + 9], sep="")
