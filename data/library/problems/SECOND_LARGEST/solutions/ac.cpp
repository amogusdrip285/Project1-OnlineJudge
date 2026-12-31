#include <iostream>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    const long long NONE = -4e18;
    long long first = NONE, second = NONE, x;
    int n;
    std::cin >> n;
    while (n--) {
        std::cin >> x;
        if (x > first) {
            second = first;
            first = x;
        } else if (x < first && x > second) {
            second = x;
        }
    }
    if (second == NONE) std::cout << "NONE\n";
    else std::cout << second << "\n";
}
