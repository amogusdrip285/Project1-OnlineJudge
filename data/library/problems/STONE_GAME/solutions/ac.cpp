#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    int n;
    std::cin >> n;
    std::vector<long long> a(n);
    for (auto &x : a) std::cin >> x;
    // lead[l]: lead of the player whose turn it is on the part that starts at l.
    std::vector<long long> lead = a;
    for (int length = 2; length <= n; length++)
        for (int l = 0; l + length <= n; l++)
            lead[l] = std::max(a[l] - lead[l + 1], a[l + length - 1] - lead[l]);
    std::cout << lead[0] << "\n";
}
