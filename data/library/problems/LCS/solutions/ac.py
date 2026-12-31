# A row of the table grows by 0 or 1 at each step, so it fits in the bits of one number.
s, t = input(), input()
places = {}
for i, c in enumerate(s):
    places[c] = places.get(c, 0) | 1 << i
row = 0
for c in t:
    x = row | places.get(c, 0)
    row = x & ~(x - (row << 1 | 1))
print((row).bit_count())
