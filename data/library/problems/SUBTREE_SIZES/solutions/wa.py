# Wrong: assumes that every boss has a smaller number.
n = int(input())
size = [0] * (n + 1)
if n > 1:
    boss = [0, 0, *map(int, input().split())]
    for i in range(n, 1, -1):
        size[boss[i]] += size[i] + 1
print(*size[1:])
