# Wrong: misses places that overlap.
s, p = input(), input()
places = []
at = s.find(p)
while at >= 0:
    places.append(at + 1)
    at = s.find(p, at + len(p))
print(len(places))
print(*places)
