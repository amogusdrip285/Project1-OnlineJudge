import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k, m = read(3)
first, second = [0] * (m + 1), [0] * (m + 1)
for x in read(n):
    first[x] += 1
for x in read(k):
    second[x] += 1
# One big multiplication: each count gets 5 bytes (a count is at most 10^10).
a = int.from_bytes(b"".join(x.to_bytes(5, "little") for x in first), "little")
b = int.from_bytes(b"".join(x.to_bytes(5, "little") for x in second), "little")
product = (a * b).to_bytes(5 * (2 * m + 2), "little")
print(*[int.from_bytes(product[5 * s : 5 * s + 5], "little") for s in range(2 * m + 1)])
