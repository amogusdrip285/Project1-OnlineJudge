import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
a = read(n)


def best(i, trees):
    if trees == 0:
        return 0
    if i >= n:
        return -(10**18)
    return max(best(i + 1, trees), a[i] + best(i + 2, trees - 1))


print(best(0, k))
