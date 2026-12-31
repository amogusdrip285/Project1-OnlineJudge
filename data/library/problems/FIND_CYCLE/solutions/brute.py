import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
roads = {frozenset(read(2)) for _ in range(m)}
while True:
    ends = [city for road in roads for city in road]
    lonely = {road for road in roads if any(ends.count(city) == 1 for city in road)}
    if not lonely:
        break
    roads -= lonely
print("YES" if roads else "NO")
