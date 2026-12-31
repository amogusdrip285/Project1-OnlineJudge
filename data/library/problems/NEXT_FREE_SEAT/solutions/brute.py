import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
taken, seats = set(), []
for seat in read(m):
    while seat in taken:
        seat = seat % n + 1
    taken.add(seat)
    seats.append(seat)
print(*seats)
