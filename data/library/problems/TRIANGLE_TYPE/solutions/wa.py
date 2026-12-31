# Wrong: a flat triangle (1 2 3) is accepted.
a, b, c = sorted(map(int, input().split()))
if a + b < c:
    print("INVALID")
else:
    print({1: "EQUILATERAL", 2: "ISOSCELES", 3: "SCALENE"}[len({a, b, c})])
