#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m;
    std::cin >> n >> m;
    std::vector<std::vector<int>> out(n + 1), in(n + 1);
    while (m--) {
        int a, b;
        std::cin >> a >> b;
        out[a].push_back(b);
        in[b].push_back(a);
    }
    // Kosaraju: order by finishing time, then search backwards from the last one.
    std::vector<int> finished;
    std::vector<bool> seen(n + 1);
    for (int s = 1; s <= n; s++) {
        if (seen[s]) continue;
        seen[s] = true;
        std::vector<std::pair<int, size_t>> stack = {{s, 0}};
        while (!stack.empty()) {
            auto &[a, next] = stack.back();
            if (next == out[a].size()) {
                finished.push_back(a);
                stack.pop_back();
                continue;
            }
            int b = out[a][next++];
            if (!seen[b]) {
                seen[b] = true;
                stack.push_back({b, 0});
            }
        }
    }
    int districts = 0, largest = 0;
    for (int i = n - 1; i >= 0; i--) {
        if (!seen[finished[i]]) continue;
        std::vector<int> group = {finished[i]};
        seen[finished[i]] = false;
        for (size_t j = 0; j < group.size(); j++)
            for (int b : in[group[j]])
                if (seen[b]) {
                    seen[b] = false;
                    group.push_back(b);
                }
        districts++;
        largest = std::max(largest, (int)group.size());
    }
    std::cout << districts << " " << largest << "\n";
}
