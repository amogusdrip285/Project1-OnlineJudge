import sys

data = sys.stdin.read().split()
numbers = iter(map(int, data))


def read(count):
    return [next(numbers) for _ in range(count)]


MOD = 1000000007
k, n = read(2)
a, c = read(k), read(k)


def times(p, q):
    # Product of two polynomials, where x^k is replaced by the rule.
    full = [0] * (2 * k)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            full[i + j] += x * y
    for i in range(2 * k - 1, k - 1, -1):
        top = full[i] % MOD
        for j in range(k):
            full[i - 1 - j] += top * c[j]
    return [x % MOD for x in full[:k]]


power = [1] + [0] * (k - 1)
for bit in bin(n - 1)[2:]:
    power = times(power, power)
    if bit == "1":
        power = times(power, [0, 1] + [0] * (k - 2) if k > 1 else [c[0]])
print(sum(x * y for x, y in zip(power, a)) % MOD)
