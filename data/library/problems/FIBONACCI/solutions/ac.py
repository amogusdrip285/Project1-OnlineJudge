# F(2k) = F(k) (2 F(k+1) - F(k)) and F(2k+1) = F(k)^2 + F(k+1)^2
MOD = 1000000007
a, b = 0, 1
for bit in bin(int(input()))[2:]:
    a, b = a * (2 * b - a) % MOD, (a * a + b * b) % MOD
    if bit == "1":
        a, b = b, (a + b) % MOD
print(a)
