import sys

MOD = 1000000007
data = list(map(int, sys.stdin.buffer.read().split()))
factorial = [1]
for i in range(1, max(data[1::2]) + 1):
    factorial.append(factorial[-1] * i % MOD)
out = []
for n, k in zip(data[1::2], data[2::2]):
    if k > n:
        out.append(0)
    else:
        out.append(factorial[n] * pow(factorial[k] * factorial[n - k], -1, MOD) % MOD)
print("\n".join(map(str, out)))
