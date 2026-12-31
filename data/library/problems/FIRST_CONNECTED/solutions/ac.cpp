#include <iostream>
#include <numeric>
#include <vector>

std::vector<int> parent;

int find(int x) {
    while (parent[x] != x) x = parent[x] = parent[parent[x]];
    return x;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m, q;
    std::cin >> n >> m >> q;
    std::vector<int> x(m), y(m), a(q), b(q), low(q, 0), high(q, m + 1);
    for (int i = 0; i < m; i++) std::cin >> x[i] >> y[i];
    for (int i = 0; i < q; i++) std::cin >> a[i] >> b[i];
    parent.resize(n + 1);
    for (bool open = true; open;) {
        open = false;
        std::vector<std::vector<int>> check(m + 1);
        for (int i = 0; i < q; i++)
            if (low[i] < high[i]) {
                check[(low[i] + high[i]) / 2].push_back(i);
                open = true;
            }
        std::iota(parent.begin(), parent.end(), 0);
        for (int built = 0; built <= m; built++) {
            if (built > 0) parent[find(x[built - 1])] = find(y[built - 1]);
            for (int i : check[built])
                if (find(a[i]) == find(b[i])) high[i] = built;
                else low[i] = built + 1;
        }
    }
    for (int i = 0; i < q; i++) std::cout << (low[i] > m ? -1 : low[i]) << "\n";
}
