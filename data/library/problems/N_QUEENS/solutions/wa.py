# Wrong: checks one diagonal only.
n = int(input())


def place(row, columns, diagonals):
    if row == n:
        return 1
    return sum(
        place(row + 1, columns | {c}, diagonals | {row + c})
        for c in range(n)
        if c not in columns and row + c not in diagonals
    )


print(place(0, frozenset(), frozenset()))
