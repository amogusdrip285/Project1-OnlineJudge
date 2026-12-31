#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    std::cin >> n;
    std::vector<int> a(n), answer(n, -1), waiting;
    for (int i = 0; i < n; i++) {
        std::cin >> a[i];
        while (!waiting.empty() && a[waiting.back()] < a[i]) {
            answer[waiting.back()] = a[i];
            waiting.pop_back();
        }
        waiting.push_back(i);
    }
    for (int i = 0; i < n; i++) std::cout << answer[i] << (i + 1 < n ? " " : "\n");
}
