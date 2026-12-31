#include <algorithm>
#include <iostream>
#include <tuple>
#include <vector>

const int SIZE = 1 << 20;
std::vector<int> cover(2 * SIZE), length(2 * SIZE);

// Counts how often each node is covered completely; the note is never passed down.
void change(int node, int left, int right, int l, int r, int by) {
    if (r <= left || right <= l) return;
    if (l <= left && right <= r) {
        cover[node] += by;
    } else {
        int middle = (left + right) / 2;
        change(2 * node, left, middle, l, r, by);
        change(2 * node + 1, middle, right, l, r, by);
    }
    if (cover[node]) length[node] = right - left;
    else length[node] = node < SIZE ? length[2 * node] + length[2 * node + 1] : 0;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<std::tuple<int, int, int, int>> edges;
    while (n--) {
        int x1, y1, x2, y2;
        std::cin >> x1 >> y1 >> x2 >> y2;
        edges.push_back({x1, y1, y2, 1});
        edges.push_back({x2, y1, y2, -1});
    }
    std::sort(edges.begin(), edges.end());
    long long area = 0;
    int before = 0;
    for (auto [x, y1, y2, by] : edges) {
        area += (long long)(x - before) * length[1];
        before = x;
        change(1, 0, SIZE, y1, y2, by);
    }
    std::cout << area << "\n";
}
