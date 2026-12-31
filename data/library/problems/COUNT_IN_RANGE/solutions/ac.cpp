#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    std::cin >> n >> q;
    std::vector<int> a(n);
    for (int &x : a) std::cin >> x;
    std::sort(a.begin(), a.end());
    while (q--) {
        int x, y;
        std::cin >> x >> y;
        auto first = std::lower_bound(a.begin(), a.end(), x);
        std::cout << std::upper_bound(first, a.end(), y) - first << "\n";
    }
}
