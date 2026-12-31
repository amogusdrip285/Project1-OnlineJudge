#include <algorithm>
#include <iostream>
#include <numeric>
#include <tuple>
#include <vector>

std::vector<int> parent;

int find(int x) {
    while (parent[x] != x) x = parent[x] = parent[parent[x]];
    return x;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m;
    std::cin >> n >> m;
    std::vector<std::tuple<int, int, int>> roads(m);
    for (auto &[c, a, b] : roads) std::cin >> a >> b >> c;
    std::sort(roads.begin(), roads.end());
    parent.resize(n + 1);
    std::iota(parent.begin(), parent.end(), 0);
    long long total = 0;
    int built = 0;
    for (auto [c, a, b] : roads) {
        a = find(a);
        b = find(b);
        if (a == b) continue;
        parent[a] = b;
        total += c;
        built++;
    }
    if (built == n - 1) std::cout << total << "\n";
    else std::cout << "IMPOSSIBLE\n";
}
