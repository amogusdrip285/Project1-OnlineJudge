#include <iostream>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int t;
    std::cin >> t;
    while (t--) {
        int n, x, all = 0;
        std::cin >> n;
        while (n--) {
            std::cin >> x;
            all ^= x;
        }
        std::cout << (all ? "FIRST" : "SECOND") << "\n";
    }
}
