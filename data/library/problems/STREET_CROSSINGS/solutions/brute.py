import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


streets = [read(4) for _ in range(read(1)[0])]
flat = [s for s in streets if s[1] == s[3]]
steep = [s for s in streets if s[0] == s[2]]
print(
    sum(a <= x <= b and y1 <= y <= y2 for a, y, b, _ in flat for x, y1, _, y2 in steep)
)
