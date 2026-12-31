#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    long long n, s;
    std::cin >> n >> s;
    std::vector<long long> a(n);
    for (auto &x : a) std::cin >> x;
    std::sort(a.begin(), a.end());
    long long pairs = 0, i = 0, j = n - 1;
    while (i < j) {
        if (a[i] + a[j] < s) i++;
        else if (a[i] + a[j] > s) j--;
        else if (a[i] == a[j]) {
            pairs += (j - i + 1) * (j - i) / 2;
            break;
        } else {
            long long left = 1, right = 1;
            while (a[i + left] == a[i]) left++;
            while (a[j - right] == a[j]) right++;
            pairs += left * right;
            i += left;
            j -= right;
        }
    }
    std::cout << pairs << "\n";
}
