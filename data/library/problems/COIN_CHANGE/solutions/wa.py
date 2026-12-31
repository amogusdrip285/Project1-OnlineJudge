# Wrong: always takes the largest coin.
n, s = map(int, input().split())
used = 0
for coin in sorted(map(int, input().split()), reverse=True):
    used += s // coin
    s %= coin
print(-1 if s else used)
