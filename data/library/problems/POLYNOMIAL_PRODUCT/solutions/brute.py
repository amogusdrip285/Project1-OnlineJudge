n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
product = [0] * (n + m + 1)
for i, x in enumerate(a):
    for j, y in enumerate(b):
        product[i + j] += x * y
print(*(x % 998244353 for x in product))
