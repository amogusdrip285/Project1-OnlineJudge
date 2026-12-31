#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    std::cin >> n >> q;
    std::vector<long long> change(n + 2);
    while (q--) {
        int l, r, x;
        std::cin >> l >> r >> x;
        change[l] += x;
        change[r + 1] -= x;
    }
    long long value = 0;
    for (int i = 1; i <= n; i++) {
        value += change[i];
        std::cout << value << (i < n ? " " : "\n");
    }
}
