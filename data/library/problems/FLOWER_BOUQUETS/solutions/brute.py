import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
d = read(n)
answer = -1
for day in sorted(set(d), reverse=True):
    row = "".join("x" if x <= day else "." for x in d)
    if row.count("x" * k) >= m:
        answer = day
print(answer)
