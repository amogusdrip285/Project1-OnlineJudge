#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    std::cin >> n >> q;
    std::vector<long long> salary(n + 1), tree(n + 1);
    std::vector<std::vector<int>> team(n + 1);
    for (int i = 1; i <= n; i++) std::cin >> salary[i];
    for (int i = 1; i < n; i++) {
        int a, b;
        std::cin >> a >> b;
        team[a].push_back(b);
    }
    // first[v]..last[v] is the block of v; a negative entry on the stack means "leaving".
    std::vector<int> first(n + 1), last(n + 1), stack = {1};
    int clock = 0;
    while (!stack.empty()) {
        int v = stack.back();
        stack.pop_back();
        if (v < 0) {
            last[-v] = clock;
            continue;
        }
        first[v] = ++clock;
        stack.push_back(-v);
        for (int b : team[v]) stack.push_back(b);
    }
    auto add = [&](int i, long long x) {
        for (; i <= n; i += i & -i) tree[i] += x;
    };
    auto sum = [&](int i) {
        long long total = 0;
        for (; i > 0; i &= i - 1) total += tree[i];
        return total;
    };
    for (int i = 1; i <= n; i++) add(first[i], salary[i]);
    while (q--) {
        int kind, v;
        std::cin >> kind >> v;
        if (kind == 1) {
            long long x;
            std::cin >> x;
            add(first[v], x - salary[v]);
            salary[v] = x;
        } else {
            std::cout << sum(last[v]) - sum(first[v] - 1) << "\n";
        }
    }
}
