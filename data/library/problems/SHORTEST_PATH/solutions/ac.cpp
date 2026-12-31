#include <functional>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m;
    std::cin >> n >> m;
    std::vector<std::vector<std::pair<int, int>>> roads(n + 1);
    while (m--) {
        int a, b, c;
        std::cin >> a >> b >> c;
        roads[a].push_back({b, c});
    }
    const long long FAR = 4e18;
    std::vector<long long> distance(n + 1, FAR);
    using State = std::pair<long long, int>;
    std::priority_queue<State, std::vector<State>, std::greater<State>> queue;
    distance[1] = 0;
    queue.push({0, 1});
    while (!queue.empty()) {
        auto [d, a] = queue.top();
        queue.pop();
        if (d > distance[a]) continue;
        for (auto [b, c] : roads[a])
            if (d + c < distance[b]) {
                distance[b] = d + c;
                queue.push({d + c, b});
            }
    }
    std::cout << (distance[n] == FAR ? -1 : distance[n]) << "\n";
}
