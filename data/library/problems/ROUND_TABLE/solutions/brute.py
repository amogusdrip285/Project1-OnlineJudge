import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from itertools import permutations

n = read(1)[0]
if n <= 4:
    count = 0
    for rest in permutations(range(1, 2 * n)):
        table = [0, *rest]
        place = {p: i for i, p in enumerate(table)}
        count += all(
            (place[2 * c] - place[2 * c + 1]) % (2 * n) in (1, 2 * n - 1)
            for c in range(n)
        )
else:
    count = 2
    for i in range(1, n):
        count = count * 2 * i % 1000000007
print(count % 1000000007)
