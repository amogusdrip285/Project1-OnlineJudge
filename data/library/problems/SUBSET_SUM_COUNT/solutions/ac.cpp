#include <iostream>
#include <vector>

std::vector<long long> a;

int count(size_t next, long long left) {
    if (next == a.size()) return left == 0;
    return count(next + 1, left) + count(next + 1, left - a[next]);
}

int main() {
    int n;
    long long s;
    std::cin >> n >> s;
    a.resize(n);
    for (auto &x : a) std::cin >> x;
    std::cout << count(0, s) << "\n";
}
