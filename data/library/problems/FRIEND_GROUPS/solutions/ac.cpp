#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>

std::vector<int> parent, size;

int find(int x) {
    while (parent[x] != x) x = parent[x] = parent[parent[x]];
    return x;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m;
    std::cin >> n >> m;
    parent.resize(n + 1);
    std::iota(parent.begin(), parent.end(), 0);
    size.assign(n + 1, 1);
    int groups = n, largest = 1;
    while (m--) {
        int a, b;
        std::cin >> a >> b;
        a = find(a);
        b = find(b);
        if (a != b) {
            if (size[a] < size[b]) std::swap(a, b);
            parent[b] = a;
            size[a] += size[b];
            groups--;
            largest = std::max(largest, size[a]);
        }
        std::cout << groups << " " << largest << "\n";
    }
}
