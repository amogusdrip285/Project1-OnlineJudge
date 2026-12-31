#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<long long> with(n + 1), without(n + 1);
    std::vector<int> boss(n + 1), order = {1};
    std::vector<std::vector<int>> team(n + 1);
    for (int i = 1; i <= n; i++) std::cin >> with[i];
    for (int i = 1; i < n; i++) {
        int a, b;
        std::cin >> a >> b;
        boss[b] = a;
        team[a].push_back(b);
    }
    for (int i = 0; i < (int)order.size(); i++)
        for (int b : team[order[i]]) order.push_back(b);
    for (int i = n - 1; i > 0; i--) {
        int b = order[i], a = boss[b];
        with[a] += without[b];
        without[a] += std::max(with[b], without[b]);
    }
    std::cout << std::max(with[1], without[1]) << "\n";
}
