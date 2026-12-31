import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


for _ in range(read(1)[0]):
    a, b = read(2)
    if b < 10**6:
        print(sum("13" not in str(x) for x in range(a, b + 1)))
        continue
    # Large numbers: subtract the bad ones, by the place of the first 13.
    count = []
    for x in (a - 1, b):
        ways = {("", True): 1}
        for digit in str(x):
            after = {}
            for (last, tight), n in ways.items():
                for d in "0123456789"[: int(digit) + 1 if tight else 10]:
                    if last + d != "13":
                        key = d, tight and d == digit
                        after[key] = after.get(key, 0) + n
            ways = after
        count.append(sum(ways.values()))
    print(count[1] - count[0])
