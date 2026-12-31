import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from bisect import bisect_right

n, m = read(2)
tickets = sorted(read(n))
for limit in read(m):
    i = bisect_right(tickets, limit)
    print(tickets.pop(i - 1) if i else -1)
