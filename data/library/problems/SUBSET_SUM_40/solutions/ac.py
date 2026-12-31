from collections import Counter

n, s = map(int, input().split())
a = list(map(int, input().split()))


def sums(numbers):
    totals = [0]
    for x in numbers:
        totals += [t + x for t in totals]
    return Counter(totals)


left, right = sums(a[: n // 2]), sums(a[n // 2 :])
print(
    sum(count * right[s - total] for total, count in left.items() if s - total in right)
)
