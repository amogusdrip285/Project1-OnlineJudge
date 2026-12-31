#include <algorithm>
#include <iostream>
#include <vector>

std::vector<long long> sums(const std::vector<long long> &a) {
    std::vector<long long> all = {0};
    for (long long x : a) {
        size_t size = all.size();
        for (size_t i = 0; i < size; i++) all.push_back(all[i] + x);
    }
    std::sort(all.begin(), all.end());
    return all;
}

int main() {
    int n;
    long long s;
    std::cin >> n >> s;
    std::vector<long long> half[2];
    for (int i = 0; i < n; i++) {
        long long x;
        std::cin >> x;
        half[i % 2].push_back(x);
    }
    auto left = sums(half[0]), right = sums(half[1]);
    long long ways = 0;
    for (long long x : left) {
        auto range = std::equal_range(right.begin(), right.end(), s - x);
        ways += range.second - range.first;
    }
    std::cout << ways << "\n";
}
