import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


n, m, k = read(3)
owner, wish = read(m), read(n)
dust, answers = [0] * n, [-1] * n
for t in range(1, k + 1):
    left, right, a = read(3)
    s = left
    while True:
        dust[owner[s - 1] - 1] += a
        if s == right:
            break
        s = s % m + 1
    for i in range(n):
        if answers[i] < 0 and dust[i] >= wish[i]:
            answers[i] = t
print(*answers, sep="\n")
