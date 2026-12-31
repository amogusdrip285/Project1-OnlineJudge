# The sums that can be made with 0, 1, 2, … coins, as the bits of one number.
n, s = map(int, input().split())
coins = [c for c in map(int, input().split()) if c <= s]
keep = (1 << s + 1) - 1
seen = new = 1
used = 0
while new and not seen >> s & 1:
    reached = 0
    for c in coins:
        reached |= new << c
    new = reached & keep & ~seen
    seen |= new
    used += 1
print(used if seen >> s & 1 else -1)
