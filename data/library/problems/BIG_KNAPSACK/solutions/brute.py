n, w = map(int, input().split())
choices = {(0, 0)}
for _ in range(n):
    weight, value = map(int, input().split())
    choices |= {(a + weight, b + value) for a, b in choices if a + weight <= w}
print(max(b for a, b in choices))
