import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


k, n, q = read(3)
baskets = read(n)
for allowed in read(q):
    print(sum(basket & ~allowed == 0 for basket in baskets))
