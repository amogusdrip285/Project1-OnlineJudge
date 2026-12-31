import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
stays = [read(2) for _ in range(n)]
best = max((sum(a <= d <= b for a, b in stays), -d) for d, _ in stays)
print(-best[1], best[0])
