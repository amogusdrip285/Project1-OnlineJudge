#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m;
    std::cin >> n >> m;
    std::vector<std::vector<std::pair<int, int>>> slopes(n + 1);
    std::vector<int> waiting(n + 1), order;
    while (m--) {
        int a, b, c;
        std::cin >> a >> b >> c;
        slopes[a].push_back({b, c});
        waiting[b]++;
    }
    for (int i = 1; i <= n; i++)
        if (!waiting[i]) order.push_back(i);
    std::vector<long long> longest(n + 1);
    long long best = 0;
    for (size_t i = 0; i < order.size(); i++) {
        int a = order[i];
        best = std::max(best, longest[a]);
        for (auto [b, c] : slopes[a]) {
            longest[b] = std::max(longest[b], longest[a] + c);
            if (--waiting[b] == 0) order.push_back(b);
        }
    }
    std::cout << best << "\n";
}
