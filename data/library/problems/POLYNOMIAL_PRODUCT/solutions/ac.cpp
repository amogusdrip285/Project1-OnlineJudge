#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

const long long MOD = 998244353;

long long power(long long a, long long b) {
    long long result = 1;
    for (; b; b /= 2, a = a * a % MOD)
        if (b % 2) result = result * a % MOD;
    return result;
}

void transform(std::vector<long long> &a) {
    int n = (int)a.size();
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n / 2;
        for (; j & bit; bit /= 2) j ^= bit;
        j ^= bit;
        if (i < j) std::swap(a[i], a[j]);
    }
    std::vector<long long> root(n / 2 + 1, 1);
    for (int length = 2; length <= n; length *= 2) {
        long long step = power(3, (MOD - 1) / length);
        for (int k = 1; k < length / 2; k++) root[k] = root[k - 1] * step % MOD;
        for (int i = 0; i < n; i += length)
            for (int k = 0; k < length / 2; k++) {
                long long x = a[i + k], y = a[i + k + length / 2] * root[k] % MOD;
                a[i + k] = x + y < MOD ? x + y : x + y - MOD;
                a[i + k + length / 2] = x - y < 0 ? x - y + MOD : x - y;
            }
    }
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m, size = 1;
    std::cin >> n >> m;
    while (size < n + m + 1) size *= 2;
    std::vector<long long> a(size), b(size);
    for (int i = 0; i <= n; i++) std::cin >> a[i];
    for (int i = 0; i <= m; i++) std::cin >> b[i];
    transform(a);
    transform(b);
    for (int i = 0; i < size; i++) a[i] = a[i] * b[i] % MOD;
    transform(a);
    std::reverse(a.begin() + 1, a.end());
    long long scale = power(size, MOD - 2);
    for (int i = 0; i <= n + m; i++) std::cout << a[i] * scale % MOD << (i < n + m ? " " : "\n");
}
