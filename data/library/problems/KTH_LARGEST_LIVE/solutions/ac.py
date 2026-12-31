import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


from bisect import insort

n, k = read(2)
best, answers = [], []
for score in read(n):
    insort(best, score)
    if len(best) > k:
        del best[0]
    answers.append(best[0] if len(best) == k else -1)
print(*answers)
