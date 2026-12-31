#include <algorithm>
#include <array>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, best = 0;
    std::cin >> n;
    std::vector<std::array<int, 2>> trie(1);
    for (int i = 0; i < n; i++) {
        int x;
        std::cin >> x;
        int node = 0;
        for (int bit = 29; bit >= 0; bit--) {
            int b = x >> bit & 1;
            if (!trie[node][b]) {
                trie[node][b] = (int)trie.size();
                trie.push_back({});
            }
            node = trie[node][b];
        }
        int other = 0, found = 0;
        for (int bit = 29; bit >= 0; bit--) {
            int b = x >> bit & 1;
            if (trie[other][1 - b]) {
                found |= 1 << bit;
                other = trie[other][1 - b];
            } else {
                other = trie[other][b];
            }
        }
        best = std::max(best, found);
    }
    std::cout << best << "\n";
}
