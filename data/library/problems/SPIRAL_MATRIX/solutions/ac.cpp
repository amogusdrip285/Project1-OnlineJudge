#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, m;
    std::cin >> n >> m;
    std::vector<std::vector<int>> a(n, std::vector<int>(m));
    for (auto &row : a)
        for (int &x : row) std::cin >> x;
    std::vector<int> out;
    int top = 0, bottom = n - 1, left = 0, right = m - 1;
    while (top <= bottom && left <= right) {
        for (int j = left; j <= right; j++) out.push_back(a[top][j]);
        top++;
        for (int i = top; i <= bottom; i++) out.push_back(a[i][right]);
        right--;
        if (top <= bottom)
            for (int j = right; j >= left; j--) out.push_back(a[bottom][j]);
        bottom--;
        if (left <= right)
            for (int i = bottom; i >= top; i--) out.push_back(a[i][left]);
        left++;
    }
    for (size_t i = 0; i < out.size(); i++) std::cout << out[i] << (i + 1 < out.size() ? " " : "\n");
}
