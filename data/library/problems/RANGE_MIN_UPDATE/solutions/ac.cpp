#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    std::cin >> n >> q;
    std::vector<int> tree(2 * n);
    for (int i = 0; i < n; i++) std::cin >> tree[n + i];
    for (int i = n - 1; i > 0; i--) tree[i] = std::min(tree[2 * i], tree[2 * i + 1]);
    while (q--) {
        int kind, a, b;
        std::cin >> kind >> a >> b;
        if (kind == 1) {
            int i = a - 1 + n;
            tree[i] = b;
            for (i /= 2; i > 0; i /= 2) tree[i] = std::min(tree[2 * i], tree[2 * i + 1]);
        } else {
            int best = 2000000000;
            for (int l = a - 1 + n, r = b + n; l < r; l /= 2, r /= 2) {
                if (l % 2) best = std::min(best, tree[l++]);
                if (r % 2) best = std::min(best, tree[--r]);
            }
            std::cout << best << "\n";
        }
    }
}
