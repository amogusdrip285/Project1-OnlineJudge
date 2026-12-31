# Pay everything above 1000 with 500s, then find the best way for the rest by trying all sums.
NOTES = (500, 200, 100, 50, 20, 10, 5, 2, 1)
n = int(input())
big = max(0, (n - 1000) // 500)
rest = n - big * 500
best = [0] * (rest + 1)
for amount in range(1, rest + 1):
    best[amount] = 1 + min(best[amount - v] for v in NOTES if v <= amount)
print(big + best[rest])
