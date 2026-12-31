from itertools import permutations

n = int(input())
d = [list(map(int, input().split())) for _ in range(n)]
print(
    min(
        sum(d[a][b] for a, b in zip((0, *middle), (*middle, 0)))
        for middle in permutations(range(1, n))
    )
)
