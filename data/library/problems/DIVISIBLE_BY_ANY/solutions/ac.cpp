#include <iostream>
#include <vector>

long long n;
std::vector<long long> primes;

// Numbers up to `limit` that none of the primes from `next` on divides.
long long none(long long limit, size_t next) {
    if (limit == 0 || next == primes.size()) return limit;
    return none(limit, next + 1) - none(limit / primes[next], next + 1);
}

int main() {
    int k;
    std::cin >> n >> k;
    primes.resize(k);
    for (auto &p : primes) std::cin >> p;
    std::cout << n - none(n, 0) << "\n";
}
