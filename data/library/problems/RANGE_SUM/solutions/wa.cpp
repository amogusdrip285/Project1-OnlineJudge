// Wrong: 32-bit prefix sums overflow.
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    std::cin >> n >> q;
    std::vector<unsigned> prefix(n + 1);
    for (int i = 1; i <= n; i++) {
        int x;
        std::cin >> x;
        prefix[i] = prefix[i - 1] + unsigned(x);
    }
    while (q--) {
        int l, r;
        std::cin >> l >> r;
        std::cout << int(prefix[r] - prefix[l - 1]) << "\n";
    }
}
