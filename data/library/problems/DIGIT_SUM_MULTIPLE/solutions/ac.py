import sys

k, d = sys.stdin.read().split()
d = int(d)
if len(k) <= 5:
    print(sum(sum(map(int, str(x))) % d == 0 for x in range(1, int(k) + 1)))
    sys.exit()
# free[j]: ways to fill the remaining places so that the digit sum is j modulo d; from right to left
free = [1] + [0] * (d - 1)
answer, total = -1, sum(map(int, k))
answer += total % d == 0
for c in reversed(k):
    total -= int(c)
    answer += sum(free[-(total + x) % d] for x in range(int(c)))
    # A window of ten neighbours, moved around the circle.
    window = sum(free[-x % d] for x in range(10))
    after = []
    for j in range(d):
        after.append(window % 1000000007)
        window += free[(j + 1) % d] - free[(j - 9) % d]
    free = after
print(answer % 1000000007)
