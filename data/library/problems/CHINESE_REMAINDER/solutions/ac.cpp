#include <iostream>
#include <numeric>

// g = gcd(a, b) and a * x + b * y = g
long long extended(long long a, long long b, long long &x, long long &y) {
    if (b == 0) {
        x = 1;
        y = 0;
        return a;
    }
    long long g = extended(b, a % b, y, x);
    y -= a / b * x;
    return g;
}

int main() {
    int n;
    std::cin >> n;
    long long x = 0, step = 1;
    while (n--) {
        long long m, r, inverse, unused;
        std::cin >> m >> r;
        long long g = extended(step % m, m, inverse, unused);
        long long missing = ((r - x) % m + m) % m;
        if (missing % g) {
            std::cout << "-1\n";
            return 0;
        }
        m /= g;
        long long times = (__int128)(missing / g) * ((inverse % m + m) % m) % m;
        x += step * times;
        step *= m;
    }
    std::cout << x << "\n";
}
