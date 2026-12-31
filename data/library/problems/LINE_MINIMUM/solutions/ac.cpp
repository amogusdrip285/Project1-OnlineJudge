// Li Chao tree: every node keeps the line that is lowest at its middle.
#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

struct Line {
    long long m = 0, c = 4e18;
    long long at(long long x) const { return m * x + c; }
};

const int SIZE = 1 << 21, OFFSET = 1 << 20;

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::vector<Line> tree(2 * SIZE);
    int q;
    std::cin >> q;
    while (q--) {
        int kind;
        std::cin >> kind;
        if (kind == 1) {
            Line line;
            std::cin >> line.m >> line.c;
            int node = 1;
            long long left = -OFFSET, right = OFFSET;
            while (true) {
                long long middle = (left + right) / 2;
                if (line.at(middle) < tree[node].at(middle)) std::swap(line, tree[node]);
                if (right - left == 1) break;
                if (line.at(left) < tree[node].at(left)) {
                    right = middle;
                    node = 2 * node;
                } else if (line.at(right - 1) < tree[node].at(right - 1)) {
                    left = middle;
                    node = 2 * node + 1;
                } else {
                    break;
                }
            }
        } else {
            long long x, best = 4e18;
            std::cin >> x;
            for (int node = int(x) + OFFSET + SIZE; node; node /= 2)
                best = std::min(best, tree[node].at(x));
            std::cout << best << "\n";
        }
    }
}
