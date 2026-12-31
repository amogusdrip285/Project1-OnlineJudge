import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, k = read(2)
a = read(n)
print(sum(a[i] ^ a[j] < k for j in range(n) for i in range(j)))
