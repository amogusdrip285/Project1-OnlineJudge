#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, k;
    std::cin >> n >> k;
    std::vector<std::vector<int>> near(n + 1);
    for (int i = 1; i < n; i++) {
        int a, b;
        std::cin >> a >> b;
        near[a].push_back(b);
        near[b].push_back(a);
    }
    std::vector<bool> removed(n + 1);
    std::vector<int> parent(n + 1), depth(n + 1), size(n + 1), count(n + 1), order;
    auto walk = [&](int start, int from, int start_depth) {
        order = {start};
        parent[start] = from;
        depth[start] = start_depth;
        for (size_t i = 0; i < order.size(); i++)
            for (int b : near[order[i]])
                if (b != parent[order[i]] && !removed[b]) {
                    parent[b] = order[i];
                    depth[b] = depth[order[i]] + 1;
                    order.push_back(b);
                }
    };
    long long pairs = 0;
    std::vector<int> parts = {1};
    while (!parts.empty()) {
        int start = parts.back();
        parts.pop_back();
        walk(start, 0, 0);
        int total = (int)order.size(), center = start;
        for (int a : order) size[a] = 1;
        for (int i = total - 1; i >= 0; i--) {
            // The first node, from the leaves up, with at least half of the tree below it.
            if (2 * size[order[i]] >= total) {
                center = order[i];
                break;
            }
            size[parent[order[i]]] += size[order[i]];
        }
        int deepest = 0;
        count[0] = 1;
        for (int b : near[center]) {
            if (removed[b]) continue;
            walk(b, center, 1);
            for (int a : order)
                if (depth[a] <= k) pairs += count[k - depth[a]];
            for (int a : order) count[depth[a]]++;
            deepest = std::max(deepest, depth[order.back()]);
            parts.push_back(b);
        }
        for (int d = 0; d <= deepest; d++) count[d] = 0;
        removed[center] = true;
    }
    std::cout << pairs << "\n";
}
