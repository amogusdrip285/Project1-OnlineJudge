#include <iostream>
#include <vector>

struct Node {
    long long sum = 0, add = 0;
};
std::vector<Node> tree;

void add(int node, int left, int right, int l, int r, long long x) {
    if (r < left || right < l) return;
    if (l <= left && right <= r) {
        tree[node].sum += x * (right - left + 1);
        tree[node].add += x;
        return;
    }
    int middle = (left + right) / 2;
    add(2 * node, left, middle, l, r, x);
    add(2 * node + 1, middle + 1, right, l, r, x);
    tree[node].sum =
        tree[2 * node].sum + tree[2 * node + 1].sum + tree[node].add * (right - left + 1);
}

// `above`: what the notes above this node add to each number.
long long sum(int node, int left, int right, int l, int r, long long above) {
    if (r < left || right < l) return 0;
    if (l <= left && right <= r) return tree[node].sum + above * (right - left + 1);
    int middle = (left + right) / 2;
    above += tree[node].add;
    return sum(2 * node, left, middle, l, r, above) +
           sum(2 * node + 1, middle + 1, right, l, r, above);
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    std::cin >> n >> q;
    tree.resize(4 * n);
    for (int i = 1; i <= n; i++) {
        int x;
        std::cin >> x;
        add(1, 1, n, i, i, x);
    }
    while (q--) {
        int kind, l, r, x;
        std::cin >> kind >> l >> r;
        if (kind == 1) {
            std::cin >> x;
            add(1, 1, n, l, r, x);
        } else {
            std::cout << sum(1, 1, n, l, r, 0) << "\n";
        }
    }
}
