import sys

n, m, *words = sys.stdin.read().split()
group, different = list(range(int(n) + 1)), []
for i, (a, kind, b) in enumerate(zip(*[iter(words)] * 3), 1):
    a, b = int(a), int(b)
    if kind == "=":
        old, new = group[a], group[b]
        group = [new if g == old else g for g in group]
    else:
        different.append((a, b))
    if any(group[x] == group[y] for x, y in different):
        print(i)
        break
else:
    print("OK")
