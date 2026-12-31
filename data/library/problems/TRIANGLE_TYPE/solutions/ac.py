a, b, c = map(int, input().split())
if a + b <= c or a + c <= b or b + c <= a:
    print("INVALID")
else:
    print({1: "EQUILATERAL", 2: "ISOSCELES", 3: "SCALENE"}[len({a, b, c})])
