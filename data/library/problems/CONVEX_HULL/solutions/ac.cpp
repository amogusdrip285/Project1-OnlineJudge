#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

using Point = std::pair<long long, long long>;

// Positive if a, b, c turn left. The products can reach 8e18, just within 64 bits.
long long turn(const Point &a, const Point &b, const Point &c) {
    __int128 cross = (__int128)(b.first - a.first) * (c.second - a.second) -
                     (__int128)(b.second - a.second) * (c.first - a.first);
    return cross > 0 ? 1 : cross < 0 ? -1 : 0;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<Point> p(n), hull;
    for (auto &[x, y] : p) std::cin >> x >> y;
    std::sort(p.begin(), p.end());
    for (int side = 0; side < 2; side++) {
        size_t base = hull.size();
        for (const Point &c : p) {
            while (hull.size() >= base + 2 && turn(hull[hull.size() - 2], hull.back(), c) <= 0)
                hull.pop_back();
            hull.push_back(c);
        }
        hull.pop_back();
        std::reverse(p.begin(), p.end());
    }
    std::cout << hull.size() << "\n";
    for (auto &[x, y] : hull) std::cout << x << " " << y << "\n";
}
