#include <iostream>
#include <numeric>

const long long MOD = 1000000007;

long long power(long long a, long long b) {
    long long result = 1;
    for (a %= MOD; b; b /= 2, a = a * a % MOD)
        if (b % 2) result = result * a % MOD;
    return result;
}

int main() {
    long long n, k, total = 0;
    std::cin >> n >> k;
    for (long long turn = 1; turn <= n; turn++) total += power(k, std::gcd(turn, n));
    std::cout << total % MOD * power(n, MOD - 2) % MOD << "\n";
}
