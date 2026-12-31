import sys

n, k, *words = sys.stdin.read().split()
people = [(int(pay), int(skills, 2)) for pay, skills in zip(words[::2], words[1::2])]
best = -1
for mask in range(1 << len(people)):
    skills = total = 0
    for i, (pay, own) in enumerate(people):
        if mask >> i & 1:
            skills |= own
            total += pay
    if skills == 2 ** int(k) - 1 and (best < 0 or total < best):
        best = total
print(best)
