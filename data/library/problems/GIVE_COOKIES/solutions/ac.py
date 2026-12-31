import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m = read(2)
wishes, cookies = sorted(read(n), reverse=True), sorted(read(m))
happy = 0
for wish in wishes:
    if cookies and cookies[-1] >= wish:
        cookies.pop()
        happy += 1
print(happy)
