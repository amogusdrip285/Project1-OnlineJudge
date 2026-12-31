#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    std::cin >> n >> q;
    std::vector<int> value(n + 1), parent(n + 1), depth(n + 1), size(n + 1, 1), heavy(n + 1);
    std::vector<int> top(n + 1), place(n + 1), order = {1}, tree(2 * n);
    std::vector<std::vector<int>> near(n + 1);
    for (int i = 1; i <= n; i++) std::cin >> value[i];
    for (int i = 1; i < n; i++) {
        int a, b;
        std::cin >> a >> b;
        near[a].push_back(b);
        near[b].push_back(a);
    }
    for (size_t i = 0; i < order.size(); i++)
        for (int b : near[order[i]])
            if (b != parent[order[i]]) {
                parent[b] = order[i];
                depth[b] = depth[order[i]] + 1;
                order.push_back(b);
            }
    size[0] = 0;
    for (int i = n - 1; i > 0; i--) {
        int a = order[i], p = parent[a];
        size[p] += size[a];
        if (size[a] > size[heavy[p]] || !heavy[p]) heavy[p] = a;
    }
    int next = 0;
    for (int a : order)
        if (a == 1 || heavy[parent[a]] != a)
            for (int b = a; b; b = heavy[b]) {
                top[b] = a;
                place[b] = next++;
            }
    for (int i = 1; i <= n; i++) tree[n + place[i]] = value[i];
    for (int i = n - 1; i > 0; i--) tree[i] = std::max(tree[2 * i], tree[2 * i + 1]);
    auto largest = [&](int l, int r) {
        int best = 0;
        for (l += n, r += n + 1; l < r; l /= 2, r /= 2) {
            if (l % 2) best = std::max(best, tree[l++]);
            if (r % 2) best = std::max(best, tree[--r]);
        }
        return best;
    };
    while (q--) {
        int kind, a, b;
        std::cin >> kind >> a >> b;
        if (kind == 1) {
            int i = n + place[a];
            tree[i] = b;
            for (i /= 2; i > 0; i /= 2) tree[i] = std::max(tree[2 * i], tree[2 * i + 1]);
            continue;
        }
        int best = 0;
        while (top[a] != top[b]) {
            if (depth[top[a]] < depth[top[b]]) std::swap(a, b);
            best = std::max(best, largest(place[top[a]], place[a]));
            a = parent[top[a]];
        }
        if (place[a] > place[b]) std::swap(a, b);
        std::cout << std::max(best, largest(place[a], place[b])) << "\n";
    }
}
