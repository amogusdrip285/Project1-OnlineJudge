#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n, q;
    std::cin >> n >> q;
    std::vector<int> a(n), l(q), r(q), order(q), answer(q);
    for (int &x : a) std::cin >> x;
    auto values = a;
    std::sort(values.begin(), values.end());
    for (int &x : a)
        x = int(std::lower_bound(values.begin(), values.end(), x) - values.begin());
    for (int i = 0; i < q; i++) {
        std::cin >> l[i] >> r[i];
        l[i]--;
    }
    std::iota(order.begin(), order.end(), 0);
    const int BLOCK = 224;
    std::sort(order.begin(), order.end(), [&](int i, int j) {
        if (l[i] / BLOCK != l[j] / BLOCK) return l[i] < l[j];
        return l[i] / BLOCK % 2 ? r[i] > r[j] : r[i] < r[j];
    });
    std::vector<int> count(n);
    int left = 0, right = 0, distinct = 0;
    for (int i : order) {
        while (left > l[i]) distinct += count[a[--left]]++ == 0;
        while (right < r[i]) distinct += count[a[right++]]++ == 0;
        while (left < l[i]) distinct -= --count[a[left++]] == 0;
        while (right > r[i]) distinct -= --count[a[--right]] == 0;
        answer[i] = distinct;
    }
    for (int x : answer) std::cout << x << "\n";
}
