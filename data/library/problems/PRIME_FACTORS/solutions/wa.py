# Wrong: loses the last prime when it is larger than the square root.
n = int(input())
p = 2
factors = []
while p * p <= n:
    while n % p == 0:
        factors.append(p)
        n //= p
    p += 1
print(*factors)
