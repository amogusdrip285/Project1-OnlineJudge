s, t = input(), input()
above = list(range(len(t) + 1))
for i, a in enumerate(s, 1):
    left = i
    row = [i]
    for j, b in enumerate(t):
        best = above[j] if a == b else above[j] + 1
        if above[j + 1] < best:
            best = above[j + 1] + 1
        if left < best:
            best = left + 1
        row.append(best)
        left = best
    above = row
print(above[-1])
