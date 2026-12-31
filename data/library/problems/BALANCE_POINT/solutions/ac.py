import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n = read(1)[0]
a = read(n)
right = sum(a)
left = 0
answer = -1
for i, x in enumerate(a):
    right -= x
    if left == right:
        answer = i + 1
        break
    left += x
print(answer)
