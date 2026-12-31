from math import gcd

x, step = 0, 1
for _ in range(int(input())):
    m, r = map(int, input().split())
    g = gcd(step, m)
    if (r - x) % g:
        x = -1
        break
    part = m // g
    x += step * ((r - x) // g * pow(step // g, -1, part) % part)
    step *= part
print(x)
