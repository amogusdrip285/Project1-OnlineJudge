#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

using Point = std::pair<long long, long long>;
std::vector<Point> p;
long long best = 9e18;

// Handles p[left..right) sorted by x, and leaves it sorted by y.
void solve(int left, int right) {
    if (right - left < 2) return;
    int middle = (left + right) / 2;
    long long x = p[middle].first;
    solve(left, middle);
    solve(middle, right);
    auto by_y = [](const Point &a, const Point &b) { return a.second < b.second; };
    std::inplace_merge(p.begin() + left, p.begin() + middle, p.begin() + right, by_y);
    std::vector<Point> strip;
    for (int i = left; i < right; i++) {
        long long dx = p[i].first - x;
        if (dx * dx >= best) continue;
        for (int j = (int)strip.size() - 1; j >= 0; j--) {
            long long dy = p[i].second - strip[j].second;
            if (dy * dy >= best) break;
            long long across = p[i].first - strip[j].first;
            best = std::min(best, across * across + dy * dy);
        }
        strip.push_back(p[i]);
    }
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    p.resize(n);
    for (auto &[x, y] : p) std::cin >> x >> y;
    std::sort(p.begin(), p.end());
    solve(0, n);
    std::cout << best << "\n";
}
