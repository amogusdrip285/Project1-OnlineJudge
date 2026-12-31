n, k = map(int, input().split())
terms = [(1, -1)]  # product of the chosen primes, sign
for p in map(int, input().split()):
    terms += [(product * p, -sign) for product, sign in terms if product * p <= n]
print(sum(sign * (n // product) for product, sign in terms[1:]))
