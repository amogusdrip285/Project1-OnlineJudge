import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


MOD = 1000000007
m, n = read(2)


def column(start):
    # Cell by cell: bit 0 says whether the next cell is covered already.
    ways = {start: 1}
    for row in range(m):
        after = {}
        for ahead, count in ways.items():
            ends = [ahead >> 1] if ahead & 1 else [(ahead | 1 << m) >> 1]
            if not ahead & 1 and row + 1 < m and not ahead & 2:
                ends.append((ahead | 2) >> 1)
            for end in ends:
                after[end] = after.get(end, 0) + count
        ways = after
    return [ways.get(end, 0) for end in range(1 << m)]


def times(a, b):
    columns = list(zip(*b, strict=True))
    return [
        [sum(x * y for x, y in zip(row, c, strict=True)) % MOD for c in columns]
        for row in a
    ]


step = [column(start) for start in range(1 << m)]
now = [[1] + [0] * (len(step) - 1)]
while n:
    if n & 1:
        now = times(now, step)
    step = times(step, step)
    n >>= 1
print(now[0][0])
