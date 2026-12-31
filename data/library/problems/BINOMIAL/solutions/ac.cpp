#include <iostream>
#include <vector>

const long long MOD = 1000000007;

long long power(long long a, long long b) {
    long long result = 1;
    for (; b; b /= 2, a = a * a % MOD)
        if (b % 2) result = result * a % MOD;
    return result;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    const int MAX = 1000000;
    std::vector<long long> factorial(MAX + 1, 1), inverse(MAX + 1);
    for (int i = 1; i <= MAX; i++) factorial[i] = factorial[i - 1] * i % MOD;
    inverse[MAX] = power(factorial[MAX], MOD - 2);
    for (int i = MAX; i > 0; i--) inverse[i - 1] = inverse[i] * i % MOD;
    int t;
    std::cin >> t;
    while (t--) {
        int n, k;
        std::cin >> n >> k;
        if (k > n) std::cout << "0\n";
        else std::cout << factorial[n] * inverse[k] % MOD * inverse[n - k] % MOD << "\n";
    }
}
