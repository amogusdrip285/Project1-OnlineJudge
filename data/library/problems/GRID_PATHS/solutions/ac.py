n, m = map(int, input().split())
above = [0] * m
for i in range(n):
    current = []
    left = 1 if i == 0 else 0
    for cell, up in zip(input(), above):
        left = 0 if cell == "*" else (left + up) % 1000000007
        current.append(left)
    above = current
print(above[-1])
