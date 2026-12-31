import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, p = read(2)
line = [(x, i) for i, x in enumerate(read(n), 1)]
minutes = 0
while True:
    first = line.index(max(line, key=lambda paper: paper[0]))
    minutes += 1
    if line[first][1] == p:
        break
    line = line[first + 1 :] + line[:first]
print(minutes)
