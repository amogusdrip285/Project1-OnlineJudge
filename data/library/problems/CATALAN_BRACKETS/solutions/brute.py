import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = int(data[0])
begin = data[1]
ways = {0: 1}  # height -> number of rows
for i in range(2 * n):
    after = {}
    for height, count in ways.items():
        for bracket, step in (("(", 1), (")", -1)):
            if height + step >= 0 and (i >= len(begin) or begin[i] == bracket):
                after[height + step] = after.get(height + step, 0) + count
    ways = after
print(ways.get(0, 0) % (10**9 + 7))
