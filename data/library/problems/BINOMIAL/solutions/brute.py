from math import comb

for _ in range(int(input())):
    n, k = map(int, input().split())
    print(comb(n, k) % 1000000007)
