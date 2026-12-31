#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    int n;
    std::cin >> n;
    std::vector<std::vector<int>> d(n, std::vector<int>(n));
    for (auto &row : d)
        for (int &x : row) std::cin >> x;
    const int FAR = 2000000000;
    std::vector<std::vector<int>> best(1 << n, std::vector<int>(n, FAR));
    best[1][0] = 0;
    for (int seen = 1; seen < 1 << n; seen += 2)
        for (int a = 0; a < n; a++) {
            if (best[seen][a] == FAR) continue;
            for (int b = 1; b < n; b++) {
                if (seen >> b & 1) continue;
                int &next = best[seen | 1 << b][b];
                next = std::min(next, best[seen][a] + d[a][b]);
            }
        }
    int answer = FAR;
    for (int a = 1; a < n; a++) answer = std::min(answer, best.back()[a] + d[a][0]);
    std::cout << answer << "\n";
}
