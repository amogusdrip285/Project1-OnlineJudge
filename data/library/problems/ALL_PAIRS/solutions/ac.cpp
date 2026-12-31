#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m, q;
    std::cin >> n >> m >> q;
    const long long FAR = 1e18;
    std::vector<std::vector<long long>> d(n + 1, std::vector<long long>(n + 1, FAR));
    for (int i = 1; i <= n; i++) d[i][i] = 0;
    while (m--) {
        long long a, b, c;
        std::cin >> a >> b >> c;
        d[a][b] = d[b][a] = std::min(d[a][b], c);
    }
    for (int via = 1; via <= n; via++)
        for (int a = 1; a <= n; a++)
            for (int b = 1; b <= n; b++) d[a][b] = std::min(d[a][b], d[a][via] + d[via][b]);
    while (q--) {
        int x, y;
        std::cin >> x >> y;
        std::cout << (d[x][y] == FAR ? -1 : d[x][y]) << "\n";
    }
}
