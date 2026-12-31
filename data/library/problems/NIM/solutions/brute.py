from functools import cache


@cache
def wins(piles):
    return any(
        not wins(tuple(sorted(piles[:i] + (left,) + piles[i + 1 :])))
        for i, size in enumerate(piles)
        for left in range(size)
    )


for _ in range(int(input())):
    input()
    print("FIRST" if wins(tuple(sorted(map(int, input().split())))) else "SECOND")
