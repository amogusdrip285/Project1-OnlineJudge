# Rolling hash modulo a large prime.
s, p = input(), input()
MOD, BASE = (1 << 61) - 1, 911382323
k = len(p)
target = current = 0
for c in p:
    target = (target * BASE + ord(c)) % MOD
drop = pow(BASE, k, MOD)
places = []
for i, c in enumerate(s):
    current = current * BASE + ord(c)
    if i >= k:
        current -= drop * ord(s[i - k])
    current %= MOD
    if i >= k - 1 and current == target:
        places.append(i - k + 2)
print(len(places))
print(*places)
