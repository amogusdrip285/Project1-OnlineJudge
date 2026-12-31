#include <iostream>
#include <utility>
#include <vector>

std::vector<std::vector<int>> near;

std::pair<int, int> farthest(int start) {
    std::vector<int> distance(near.size(), -1), order = {start};
    distance[start] = 0;
    for (size_t i = 0; i < order.size(); i++)
        for (int next : near[order[i]])
            if (distance[next] < 0) {
                distance[next] = distance[order[i]] + 1;
                order.push_back(next);
            }
    return {order.back(), distance[order.back()]};
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    near.resize(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        std::cin >> a >> b;
        near[a].push_back(b);
        near[b].push_back(a);
    }
    std::cout << farthest(farthest(1).first).second << "\n";
}
