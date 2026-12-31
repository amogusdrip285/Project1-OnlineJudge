# Wrong: stops after correcting for pairs.
from itertools import combinations

n, k = map(int, input().split())
primes = list(map(int, input().split()))
print(
    sum(n // p for p in primes) - sum(n // (p * q) for p, q in combinations(primes, 2))
)
