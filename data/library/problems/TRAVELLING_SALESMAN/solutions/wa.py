# Wrong: always goes to the nearest town that is left.
n = int(input())
d = [list(map(int, input().split())) for _ in range(n)]
at = total = 0
left = set(range(1, n))
while left:
    nearest = min(left, key=lambda b: d[at][b])
    total += d[at][nearest]
    at = nearest
    left.remove(at)
print(total + d[at][0])
