# Turns with the same gcd d are counted together: there are phi(n / d) of them.
MOD = 1000000007
n, k = map(int, input().split())


def phi(m):
    result, p = m, 2
    while p * p <= m:
        if m % p == 0:
            result -= result // p
            while m % p == 0:
                m //= p
        p += 1
    return result - result // m if m > 1 else result


total = sum(phi(n // d) * pow(k, d, MOD) for d in range(1, n + 1) if n % d == 0)
print(total * pow(n, -1, MOD) % MOD)
