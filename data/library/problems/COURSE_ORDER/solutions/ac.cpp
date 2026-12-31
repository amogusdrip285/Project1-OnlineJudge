#include <functional>
#include <iostream>
#include <queue>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m;
    std::cin >> n >> m;
    std::vector<std::vector<int>> after(n + 1);
    std::vector<int> waiting(n + 1), order;
    while (m--) {
        int a, b;
        std::cin >> a >> b;
        after[a].push_back(b);
        waiting[b]++;
    }
    std::priority_queue<int, std::vector<int>, std::greater<int>> ready;
    for (int i = 1; i <= n; i++)
        if (!waiting[i]) ready.push(i);
    while (!ready.empty()) {
        int a = ready.top();
        ready.pop();
        order.push_back(a);
        for (int b : after[a])
            if (--waiting[b] == 0) ready.push(b);
    }
    if ((int)order.size() < n) {
        std::cout << "IMPOSSIBLE\n";
        return 0;
    }
    for (int i = 0; i < n; i++) std::cout << order[i] << (i + 1 < n ? " " : "\n");
}
