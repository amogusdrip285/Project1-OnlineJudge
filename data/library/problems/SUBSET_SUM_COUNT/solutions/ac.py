# Ways to reach each sum, adding one number at a time.
n, s = map(int, input().split())
ways = {0: 1}
for x in map(int, input().split()):
    updated = dict(ways)
    for total, count in ways.items():
        updated[total + x] = updated.get(total + x, 0) + count
    ways = updated
print(ways.get(s, 0))
