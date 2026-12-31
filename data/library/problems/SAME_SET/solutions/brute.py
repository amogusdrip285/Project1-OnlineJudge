n, q = map(int, input().split())
row = list(map(int, input().split()))
for _ in range(q):
    a, b, k = map(int, input().split())
    same = sorted(row[a - 1 : a + k - 1]) == sorted(row[b - 1 : b + k - 1])
    print("YES" if same else "NO")
